"""Check the plugin manifests and the skill against the Agent Skills specification."""

import json
import re
from pathlib import Path

import agent_skills
import yaml

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills/github-markdown"
MANIFESTS = (".claude-plugin/plugin.json", "plugin.json", "gemini-extension.json", "package.json")
MARKETPLACES = (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json")


def check_manifests():
    loaded = [json.loads((ROOT / path).read_text(encoding="utf-8")) for path in MANIFESTS]
    for key in ("name", "version", "description"):
        values = {manifest[key] for manifest in loaded}
        assert len(values) == 1, f"{key} differs between manifests: {values}"

    for path in MARKETPLACES:
        market = json.loads((ROOT / path).read_text(encoding="utf-8"))
        assert market["name"] == loaded[0]["name"], f"{path}: marketplace name must match"
        assert [p["name"] for p in market["plugins"]] == [loaded[0]["name"]], f"{path}: entry name"

    version = loaded[0]["version"]
    assert re.fullmatch(r"\d+\.\d+\.\d+", version), "version must be X.Y.Z"
    for path in ("README.md", "docs/install.md"):
        text = (ROOT / path).read_text(encoding="utf-8")
        # "# vX.Y.Z" is the version of a pinned action in an example
        tags = set(re.findall(r"(?<!# )\bv\d+\.\d+\.\d+\b", text))
        assert tags == {f"v{version}"}, f"{path} must use tag v{version}, found {tags}"
    return version


def check_skill(version):
    errors = agent_skills.check(SKILL_DIR)
    assert not errors, "Agent Skills specification:\n" + "\n".join(errors)

    fields, _ = agent_skills.parse((SKILL_DIR / "SKILL.md").read_text(encoding="utf-8"))
    assert fields["metadata"]["version"] == version, "SKILL.md version differs from the manifests"
    for path in (SKILL_DIR / "assets/templates").glob("*.yml"):
        yaml.safe_load(path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    check_skill(check_manifests())
    print("ok")
