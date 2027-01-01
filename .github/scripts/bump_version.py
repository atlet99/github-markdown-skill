"""Write the next version everywhere if the skill or its OpenCode plugin changed since the last release.

Prints the version to release, or nothing. Used by release.yml.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

SKILL = "skills/github-markdown"
RELEASED = (SKILL, "opencode.js", "package.json")  # the same paths as in release.yml
# Either `version: "X.Y.Z"` or the tag vX.Y.Z
VERSION_FILES = (
    f"{SKILL}/SKILL.md",
    ".claude-plugin/plugin.json",
    "plugin.json",
    "gemini-extension.json",
    "package.json",
)
TAG_FILES = (
    ".claude-plugin/marketplace.json",
    ".agents/plugins/marketplace.json",
    "README.md",
    "docs/install.md",
)


def git(root, *args):
    return subprocess.run(
        ["git", "-C", str(root), *args], check=True, capture_output=True, text=True
    ).stdout


def next_version(current, subjects):
    """A new capability raises the minor version, anything else the patch version."""
    major, minor, patch = map(int, current.split("."))
    if any(re.match(r"\[(ADD|FEATURE)\]", subject) for subject in subjects):
        return f"{major}.{minor + 1}.0"
    return f"{major}.{minor}.{patch + 1}"


def replace(root, path, pattern, replacement):
    file = root / path
    text, count = re.subn(pattern, replacement, file.read_text(encoding="utf-8"))
    if not count:
        raise SystemExit(f"{path}: current version not found")
    file.write_text(text, encoding="utf-8")


def bump(root):
    manifest = json.loads((root / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    current = manifest["version"]
    if not git(root, "tag", "--list", f"v{current}").strip():
        return current  # raised by hand (a major version), or retrying a failed release
    subjects = git(root, "log", "--format=%s", f"v{current}..HEAD", "--", *RELEASED).splitlines()
    if not subjects:
        return ""
    new = next_version(current, subjects)
    old = re.escape(current)
    for path in VERSION_FILES:
        replace(root, path, rf'(\bversion"?: "){old}"', rf'\g<1>{new}"')
    for path in TAG_FILES:
        replace(root, path, rf"\bv{old}\b", f"v{new}")
    return new


if __name__ == "__main__":
    sys.stdout.write(bump(Path(__file__).resolve().parents[2]))
