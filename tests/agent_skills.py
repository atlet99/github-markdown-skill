"""Agent Skills specification as checks. `check(skill_dir)` returns a list of errors.

Source: https://github.com/agentskills/agentskills at SPEC_COMMIT:
docs/specification.mdx, docs/skill-creation/*.mdx and skills-ref (the reference validator,
which its authors call a demonstration, so its rules are repeated here and not imported).

Required by the specification or by skills-ref:
  - SKILL.md with YAML frontmatter that strict parsers accept, and no unknown fields
  - name: 1-64 of a-z, 0-9 and single inner hyphens, equal to the directory name
  - description: 1-1024 characters; compatibility: 1-500, if present
  - license and allowed-tools: strings; metadata: a map of strings to strings

Recommended there, required here:
  - the description says when to use the skill
  - SKILL.md under 500 lines and about 5000 tokens, with a non-empty body
  - file references are relative to the skill root and exist
  - SKILL.md names every bundled file, so nothing is reachable only through another file
  - scripts answer --help and never wait for input
"""

import re
import subprocess
import sys

import yaml

# The reviewed commit of 2026-11-04. .github/scripts/check_spec.py compares it with upstream every week.
SPEC_COMMIT = "83021e2be457a9b6679148719c1f6074f0ad975e"

FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
BUNDLED = ("scripts", "references", "assets")
INTERPRETERS = {".py": sys.executable, ".sh": "bash"}


def parse(text):
    """Return (fields, body); raise ValueError if some client could fail to read the file."""
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match:
        raise ValueError("SKILL.md must start with frontmatter between two --- lines")
    front, body = match.groups()
    if "---" in front:
        raise ValueError("frontmatter must not contain ---: skills-ref cuts it there")
    try:
        # skills-ref uses StrictYAML, which rejects these; PyYAML silently accepts them.
        for event in yaml.parse(front):
            if (
                isinstance(event, yaml.AliasEvent)
                or getattr(event, "anchor", None)
                or getattr(event, "tag", None)
                or getattr(event, "flow_style", None)
            ):
                raise ValueError("frontmatter must not use anchors, tags, {} or []")
        root = yaml.compose(front)
        if not isinstance(root, yaml.MappingNode):
            raise ValueError("frontmatter must be a mapping")
        for node in (root, *(value for _, value in root.value)):
            if isinstance(node, yaml.MappingNode):
                keys = [key.value for key, _ in node.value]
                if len(keys) != len(set(keys)):
                    raise ValueError("frontmatter has duplicate keys")
        return yaml.safe_load(front), body
    except yaml.YAMLError as error:
        raise ValueError(f"invalid YAML in frontmatter: {error}") from error


def check_fields(fields, directory_name):
    errors = [f"unknown frontmatter field: {key}" for key in fields.keys() - FIELDS]

    def text(key, limit=None):
        value = fields[key]
        if not isinstance(value, str) or not value.strip():
            errors.append(f"{key} must be a non-empty string")
        elif limit and len(value) > limit:
            errors.append(f"{key} has {len(value)} characters, the limit is {limit}")
        else:
            return value
        return None

    for key in ("name", "description"):
        if key not in fields:
            errors.append(f"{key} is required")
    if "name" in fields and (name := text("name", 64)):
        # skills-ref also accepts other alphabets, but the specification lists a-z and 0-9.
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
            errors.append("name may contain only a-z, 0-9 and single hyphens between them")
        if name != directory_name:
            errors.append(f"name {name!r} must match the directory {directory_name!r}")
    description = text("description", 1024) if "description" in fields else None
    if description and not re.search(r"\buse\b", description, re.I):
        errors.append("description must say when to use the skill (Use when ...)")
    for key, limit in (("compatibility", 500), ("license", None), ("allowed-tools", None)):
        if key in fields:
            text(key, limit)
    if "metadata" in fields:
        metadata = fields["metadata"]
        if not isinstance(metadata, dict):
            errors.append("metadata must be a mapping")
        elif not all(isinstance(item, str) for pair in metadata.items() for item in pair):
            errors.append("metadata keys and values must be strings: quote numbers and dates")
    return errors


def check_references(skill_dir, skill_text):
    errors = []
    for document in sorted(skill_dir.rglob("*.md")):
        name = document.relative_to(skill_dir)
        if name.parts[0] == "assets":
            continue  # links in a template belong to the repository it is copied to
        text = document.read_text(encoding="utf-8")
        # This skill is about Markdown, so links inside code are only examples.
        prose = re.sub(
            r"(?ms)^ *(`{3,})[^`\n]*\n.*?^ *\1`*$|(?<!`)(`+)(?!`).+?(?<!`)\2(?!`)", "", text
        )
        links = re.findall(r"\]\((?![a-z]+:|#)([^)\s#]+)", prose)
        paths = re.findall(rf"(?<![\w./-])(?:{'|'.join(BUNDLED)})/[\w./-]*\w", text)
        for path in sorted({*links, *paths}):
            if path.startswith("/") or ".." in path.split("/"):
                errors.append(f"{name}: {path} must be relative to the skill root")
            elif not (skill_dir / path).exists():
                errors.append(f"{name}: {path} does not exist in the skill")
    for directory in BUNDLED:
        for path in sorted((skill_dir / directory).rglob("*")):
            if not path.is_file() or "__pycache__" in path.parts or path.name == ".DS_Store":
                continue
            relative = path.relative_to(skill_dir).as_posix()
            if not re.search(rf"(?<![\w./-]){re.escape(relative)}(?![\w/-])", skill_text):
                errors.append(f"SKILL.md does not mention {relative}")
    return errors


def check_scripts(skill_dir):
    errors = []
    for path in sorted((skill_dir / "scripts").glob("*")):
        if path.suffix not in INTERPRETERS:
            continue
        text = path.read_text(encoding="utf-8")
        if re.search(r"^\s*(read|select)\s|\binput\(|\bgetpass\b", text, re.M):
            errors.append(f"scripts/{path.name} must not wait for input")
            continue
        command = [INTERPRETERS[path.suffix], str(path), "--help"]
        try:
            result = subprocess.run(  # noqa: S603 - our own scripts
                command, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=10
            )
        except subprocess.TimeoutExpired:
            errors.append(f"scripts/{path.name} --help does not finish")
            continue
        if result.returncode != 0 or "usage:" not in result.stdout.lower():
            errors.append(f"scripts/{path.name} --help must print its usage and exit with 0")
    return errors


def check(skill_dir):
    # Compare the exact name: on macOS "skill.md" also opens as SKILL.md.
    if not skill_dir.is_dir() or "SKILL.md" not in [p.name for p in skill_dir.iterdir()]:
        return [f"{skill_dir} has no SKILL.md"]
    try:
        text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
        fields, body = parse(text)
    except ValueError as error:
        return [str(error)]

    errors = check_fields(fields, skill_dir.resolve().name)
    if not body.strip():
        errors.append("SKILL.md has no instructions after the frontmatter")
    if len(text.splitlines()) >= 500:
        errors.append("SKILL.md must stay under 500 lines: move details to references/")
    if len(body) / 4 >= 5000:  # shortcut: 4 characters per token, good enough for English
        errors.append("SKILL.md must stay under about 5000 tokens: move details to references/")
    return errors + check_references(skill_dir, text) + check_scripts(skill_dir)
