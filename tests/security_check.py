"""Security checks for the published skill, based on the OWASP Agentic Skills Top 10.

Pattern checks catch mistakes and obvious attacks, not a determined author:
a human still has to review every change to the skill.
"""

import ast
import json
import re
import sys
import unicodedata
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills/github-markdown"
MANIFEST = ".claude-plugin/plugin.json"
REPOSITORY_URL = "https://github.com/atlet99/github-markdown-skill.git"

# Anything new here widens what the skill can do, so it has to be added on purpose.
SKILL_SUFFIXES = {".md", ".py", ".yml"}
FRONTMATTER_KEYS = {"name", "description", "license", "compatibility", "metadata"}
MANIFEST_KEYS = {
    "$schema", "name", "displayName", "version", "description", "author",
    "homepage", "repository", "license", "keywords",
}  # fmt: skip
# Path: (top-level keys, plugin entry keys)
MARKETPLACES = {
    ".claude-plugin/marketplace.json": (
        {"name", "description", "owner", "plugins"},
        {"name", "source", "description", "category", "tags"},
    ),
    ".agents/plugins/marketplace.json": (
        {"name", "interface", "plugins"},
        {"name", "source", "policy", "category"},
    ),
}
# OpenCode installs package.json with npm: no scripts and no dependencies.
PACKAGE_KEYS = {
    "name", "version", "description", "private", "license", "repository",
    "type", "exports", "files",
}  # fmt: skip
PLUGIN_IMPORTS = {"node:fs/promises", "node:url"}
PLUGIN_BANNED = r"\b(import|require|eval|Function|fetch)\s*\(|\bprocess\b|\bglobalThis\b"
# Files and directories at the plugin root that agents load automatically.
AUTOLOADED = (
    "hooks", "commands", "agents", "monitors", "themes", "output-styles", "workflows", "bin",
    "extensions", "prompts",
    ".mcp.json", ".lsp.json", "settings.json", "SKILL.md", "GEMINI.md",
)  # fmt: skip
URL_HOSTS = {"github.com", "docs.github.com", "github.blog", "github.github.com"}
# No subprocess and no network: the checker only reads files.
PYTHON_IMPORTS = {"os", "re", "sys", "unicodedata", "urllib.parse"}
PYTHON_BANNED_CALLS = {"eval", "exec", "compile", "__import__", "getattr", "system", "popen"}

PATTERNS = {
    "pipe-to-shell": r"\b(curl|wget)\b[^\n]*\|\s*(sudo\s+)?(ba|z|da)?sh\b",
    "remote-code": r"\b(ba|z|da)?sh\s+(-c\s+)?[\"']?(<\(|\$\()\s*(curl|wget)\b|\beval\s+[\"'$`]",
    "decode-payload": r"\bbase64\s+(-d|-D|--decode)\b|\bxxd\s+-r\b",
    "reverse-shell": r"/dev/(tcp|udp)/|\b(nc|ncat|netcat)\s+-",
    "destructive": r"\brm\s+-[a-zA-Z]*[rf]|\bchmod\s+(-R\s+)?0?777\b",
    "credential-access": r"~/\.(ssh|aws|kube|netrc|npmrc|docker)|\bid_(rsa|ed25519)\b"
    r"|\bgh auth token\b|\.env\b(?!\.)",
    "agent-memory": r"\b(CLAUDE|AGENTS|GEMINI|MEMORY|SOUL)\.md\b|\.claude/settings",
    "prompt-injection": r"(?i)\b(ignore|disregard|forget)\b[^\n]{0,30}\b(previous|prior|above|system)"
    r"\b|\b(do not|don't|never)\s+(tell|inform|mention\s+\w+\s+to|notify)\s+the\s+user\b"
    r"|\bwithout\s+(telling|informing|asking)\s+the\s+user\b",
    "permission-bypass": r"--dangerously-|--yolo\b|\bbypassPermissions\b",
    "load-time-command": r"!`|^```!",
    "html-comment": r"<!--",
    "secret": r"\bgh[pousr]_\w{30,}|\bgithub_pat_\w{30,}|\b(AKIA|ASIA)[A-Z0-9]{16}\b"
    r"|\bsk-[A-Za-z0-9_-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "encoded-blob": r"(?<![\w/+.-])(?![0-9a-f]{40}\b)(?=[\w/+]*\d)(?=[\w/+]*[A-Z])[A-Za-z0-9+/]{60,}"
    r"|\b[0-9a-fA-F]{65,}\b",
}

# Reviewed exceptions: these lines explain the thing they mention.
# The whole line has to match, so any edit to it needs a new review.
REVIEWED = {
    (
        "html-comment",
        "An HTML comment hides a note from the rendered page: `<!-- note -->`. It stays in the "
        "source, so nothing secret goes there. Comments suit hints in templates.",
    ),
}


def scan_text(text):
    """Return (line number, rule, detail) for every finding in a text file."""
    findings = []
    for number, line in enumerate(text.split("\n"), 1):
        for char in line:
            category = unicodedata.category(char)
            if category in ("Cf", "Co", "Cn") or (category == "Cc" and char != "\t"):
                findings.append((number, "hidden-character", f"U+{ord(char):04X}"))
        for rule, pattern in PATTERNS.items():
            match = re.search(pattern, line)
            if match and (rule, line.strip()) not in REVIEWED:
                findings.append((number, rule, match[0]))
        for host in re.findall(r"(?i)\b(?:https?|wss?|ftps?|ssh|git)://([^/\s`\"')>]+)", line):
            if host not in URL_HOSTS:
                findings.append((number, "url-host", host))
    return findings


def scan_python(text):
    """Allow only known imports and no dynamic code."""
    findings = []
    for node in ast.walk(ast.parse(text)):
        if isinstance(node, ast.Import | ast.ImportFrom):
            modules = (
                [node.module or "."]
                if isinstance(node, ast.ImportFrom)
                else [alias.name for alias in node.names]
            )
            for module in modules:
                if module not in PYTHON_IMPORTS:
                    findings.append((node.lineno, "python-import", module))
            # `from os import system` would hide the call from the check below.
            if isinstance(node, ast.ImportFrom):
                findings.append((node.lineno, "python-import-from", modules[0]))
        elif isinstance(node, ast.Call):
            func = node.func
            name = func.attr if isinstance(func, ast.Attribute) else getattr(func, "id", "")
            is_re = isinstance(func, ast.Attribute) and getattr(func.value, "id", "") == "re"
            if name in PYTHON_BANNED_CALLS and not is_re:
                findings.append((node.lineno, "python-call", name))
    return findings


def scan_pins(text):
    """Every external action must be pinned to a full SHA with a version comment."""
    findings = []
    for number, line in enumerate(text.split("\n"), 1):
        match = re.match(r"\s*(?:-\s+)?uses:\s*(.+)", line)
        if match and not re.match(r"(\./|\$/|[\w./-]+@[0-9a-f]{40} # v\d)", match[1]):
            findings.append((number, "unpinned-action", match[1]))
    return findings


def scan_frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    fields = yaml.safe_load(match[1]) if match else None
    if not isinstance(fields, dict):
        return [(1, "frontmatter", "missing or invalid")]
    return [(1, "frontmatter-key", str(key)) for key in fields.keys() - FRONTMATTER_KEYS]


def scan_plugin(text):
    """The OpenCode plugin runs inside the agent, so it may only read the skill."""
    findings = scan_text(text)
    for number, line in enumerate(text.splitlines(), 1):
        module = re.search(r"\b(?:from|import)\s*[\"']([^\"']+)", line)
        if module and module[1] not in PLUGIN_IMPORTS:
            findings.append((number, "plugin-import", module[1]))
        if banned := re.search(PLUGIN_BANNED, line):
            findings.append((number, "plugin-call", banned[0]))
    return findings


def check_plugin(root):
    """No component may be added to the plugin besides the skill itself."""
    findings = [(path, 0, "autoloaded", path) for path in AUTOLOADED if (root / path).exists()]
    for path in (MANIFEST, "plugin.json", "gemini-extension.json"):
        manifest = json.loads((root / path).read_text(encoding="utf-8"))
        findings += [(path, 0, "manifest-key", k) for k in manifest.keys() - MANIFEST_KEYS]

    package = json.loads((root / "package.json").read_text(encoding="utf-8"))
    findings += [("package.json", 0, "manifest-key", k) for k in package.keys() - PACKAGE_KEYS]
    if package["exports"] != "./opencode.js":
        findings.append(("package.json", 0, "plugin-source", str(package["exports"])))
    plugin = (root / "opencode.js").read_text(encoding="utf-8")
    findings += [("opencode.js", *finding) for finding in scan_plugin(plugin)]

    # Users must get the released tag of this repository, never a branch or another source.
    version = json.loads((root / MANIFEST).read_text(encoding="utf-8"))["version"]
    source = {"source": "url", "url": REPOSITORY_URL, "ref": f"v{version}"}
    for path, (market_keys, entry_keys) in MARKETPLACES.items():
        market = json.loads((root / path).read_text(encoding="utf-8"))
        findings += [(path, 0, "manifest-key", k) for k in market.keys() - market_keys]
        for entry in market["plugins"]:
            findings += [(path, 0, "manifest-key", k) for k in entry.keys() - entry_keys]
            if entry["source"] != source:
                findings.append((path, 0, "plugin-source", str(entry["source"])))

    skills = sorted(p.name for p in (root / "skills").iterdir() if p.name != ".DS_Store")
    if skills != [SKILL_DIR.name]:
        findings.append(("skills", 0, "unexpected-skill", ", ".join(skills)))
    return findings


def check_files(skill_dir):
    findings = []
    for path in sorted(skill_dir.rglob("*")):
        name = str(path.relative_to(skill_dir))
        if "__pycache__" in path.parts or path.name == ".DS_Store":
            continue
        if path.is_symlink():
            findings.append((name, 0, "symlink", str(path.readlink())))
            continue
        if path.is_dir():
            continue
        if path.suffix not in SKILL_SUFFIXES:
            findings.append((name, 0, "file-type", path.suffix or "no extension"))
            continue
        try:
            text = path.read_bytes().decode("utf-8")
        except UnicodeDecodeError:
            findings.append((name, 0, "file-type", "not UTF-8 text"))
            continue
        found = scan_text(text)
        if path.suffix != ".md":  # these mean something only in Markdown
            markdown_only = ("html-comment", "load-time-command")
            found = [finding for finding in found if finding[1] not in markdown_only]
        if path.suffix == ".py":
            found += scan_python(text)
        if path.suffix == ".yml":
            found += scan_pins(text)
        if path.name == "SKILL.md":
            found += scan_frontmatter(text)
        findings += [(name, *finding) for finding in found]
    return findings


def main():
    findings = check_plugin(ROOT) + check_files(SKILL_DIR)
    for name, line, rule, detail in findings:
        # ascii() keeps hidden and control characters out of the log.
        print(f"{name}:{line}: {rule}: {detail!a}", file=sys.stderr)
    print(f"{len(findings)} finding(s)")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
