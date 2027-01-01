import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".github/scripts"))

import add_contributors  # noqa: E402


def person(login, name="Some Name"):
    return {"name": name, "user": {"login": login} if login else None}


# git-cliff rejects a context without these fields
FORGES = ("github", "gitlab", "gitea", "bitbucket", "azure_devops")
NO_REMOTE = {"pr_numbers": [], "pr_labels": [], "is_first_time": False} | dict.fromkeys(
    ("username", "pr_author", "pr_title", "pr_number")
)
SIGNATURE = {"name": "x", "email": "x", "timestamp": 1798761600}


def release(version, *commits):
    """A release as git-cliff describes it, with commits as (SHA, message)."""
    return {
        "version": version,
        "timestamp": 1798761600,
        "submodule_commits": {},
        **{forge: {"contributors": []} for forge in FORGES},
        "commits": [
            {
                "id": sha,
                "message": message,
                "group": "Fixed",
                "links": [],
                "author": SIGNATURE,
                "committer": SIGNATURE,
                "merge_commit": False,
                **dict.fromkeys(FORGES, NO_REMOTE),
            }
            for sha, message in commits
        ],
    }


AUTHORS = {
    "1" * 40: [person("jane")],
    "2" * 40: [person("atlet99"), person("jane"), person("bob"), person("claude")],
    "3" * 40: [person("atlet99")],
    "4" * 40: [person("dependabot[bot]"), person(None, "dependabot[bot]")],
}


class AddContributors(unittest.TestCase):
    def test_credit(self):
        self.assertEqual(add_contributors.credit(person("jane")), "@jane")
        self.assertEqual(add_contributors.credit(person(None, "Jane O'Neil")), "Jane O'Neil")
        self.assertEqual(add_contributors.credit(person(None, "[@x](evil) <b>")), "xevil b")
        for login in ("atlet99", "dependabot[bot]", "Copilot", "claude"):
            self.assertIsNone(add_contributors.credit(person(login)), login)
        self.assertIsNone(add_contributors.credit(person(None, "")))

    def test_newcomers_are_new_only_once(self):
        releases = add_contributors.add_contributors(
            [release("v1.1.0", ("2" * 40, "b")), release("v1.0.0", ("1" * 40, "a"))], AUTHORS
        )
        self.assertEqual(
            [r["extra"]["contributors"] for r in releases],
            [
                [{"name": "@jane", "is_new": False}, {"name": "@bob", "is_new": True}],
                [{"name": "@jane", "is_new": True}],
            ],
        )

    def render(self, *commits):
        releases = add_contributors.add_contributors([release("v1.0.0", *commits)], AUTHORS)
        with tempfile.TemporaryDirectory() as tmp:
            context = Path(tmp) / "context.json"
            context.write_text(json.dumps(releases), encoding="utf-8")
            return subprocess.run(  # noqa: S603 - git-cliff from the same environment
                [
                    str(Path(sys.executable).parent / "git-cliff"),
                    "--offline",
                    "--config",
                    str(ROOT / "cliff.toml"),
                    "--from-context",
                    str(context),
                ],
                check=True,
                capture_output=True,
                text=True,
            ).stdout

    def test_notes_thank_contributors(self):
        text = self.render(("2" * 40, "[FIX] - fix a;"), ("3" * 40, "[FIX] - fix b;"))
        self.assertIn("- Fix a by @jane, @bob (", text)
        self.assertIn("- Fix b (", text)
        self.assertIn("### Thank you\n", text)
        self.assertIn("- @jane, welcome", text)
        self.assertNotIn("atlet99,", text)

    def test_notes_without_contributors(self):
        text = self.render(("3" * 40, "[FIX] - fix b;"), ("4" * 40, "[CI] - raise c;"))
        self.assertNotIn("Thank you", text)
        self.assertNotIn(" by @", text)


if __name__ == "__main__":
    unittest.main()
