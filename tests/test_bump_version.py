"""Run: python -m unittest discover -s tests"""

import shutil
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".github/scripts"))

import bump_version  # noqa: E402


class Bump(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        for path in bump_version.VERSION_FILES + bump_version.TAG_FILES:
            (self.root / path).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / path, self.root / path)
        # Start from a fixed version, whatever the repository is at.
        current = bump_version.json.loads((ROOT / "plugin.json").read_text())["version"]
        for path in bump_version.VERSION_FILES:
            bump_version.replace(self.root, path, rf'(version"?: "){current}"', r'\g<1>1.2.3"')
        for path in bump_version.TAG_FILES:
            bump_version.replace(self.root, path, rf"\bv{current}\b", "v1.2.3")
        self.git("init", "-q")
        self.commit("[INIT] - start;")

    def git(self, *args):
        config = ("user.name=t", "user.email=t@example.com", "commit.gpgsign=false")
        flags = [part for item in config for part in ("-c", item)]
        return bump_version.git(self.root, *flags, *args)

    def commit(self, subject):
        self.git("add", "-A", "-f")
        self.git("commit", "-q", "--no-verify", "-m", subject)

    def change(self, path, subject):
        with (self.root / path).open("a", encoding="utf-8") as file:
            file.write("\nchange\n")
        self.commit(subject)

    def test_untagged_version_is_released_as_is(self):
        self.assertEqual(bump_version.bump(self.root), "1.2.3")
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_changes_outside_the_skill_are_not_released(self):
        self.git("tag", "--no-sign", "v1.2.3")
        self.change("README.md", "[FEATURE] - not part of the skill;")
        self.assertEqual(bump_version.bump(self.root), "")
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_plugin_change_is_released(self):
        self.git("tag", "--no-sign", "v1.2.3")
        self.change("opencode.js", "[FEATURE] - add plugin;")
        self.assertEqual(bump_version.bump(self.root), "1.3.0")

    def test_skill_change_raises_every_version(self):
        self.git("tag", "--no-sign", "v1.2.3")
        self.change("skills/github-markdown/SKILL.md", "[FIX] - wording;")
        self.assertEqual(bump_version.bump(self.root), "1.2.4")
        for path in bump_version.VERSION_FILES + bump_version.TAG_FILES:
            text = (self.root / path).read_text(encoding="utf-8")
            self.assertIn("1.2.4", text, path)
            self.assertNotIn("1.2.3", text, path)

    def test_new_capability_raises_the_minor_version(self):
        subjects = ["[FIX] - a;", "[FEATURE] - b; (#2)"]
        self.assertEqual(bump_version.next_version("1.2.3", subjects), "1.3.0")


if __name__ == "__main__":
    unittest.main()
