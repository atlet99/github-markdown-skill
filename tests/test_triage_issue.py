import json
import re
import sys
import unittest
from pathlib import Path
from unittest import mock

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".github/scripts"))

import triage_issue  # noqa: E402

FORMS = {
    path.name: yaml.safe_load(path.read_text(encoding="utf-8"))
    for path in (ROOT / ".github/ISSUE_TEMPLATE").glob("[0-9]*.yml")
}
LABELS = {
    label["name"]: label for label in json.loads((ROOT / ".github/labels.json").read_text("utf-8"))
}
RELEASES = [
    {"tag_name": tag, "published_at": f"{date}T10:00:00Z", "draft": False}
    for tag, date in (("v1.9.0", "2026-11-01"), ("v1.10.0", "2026-12-01"), ("v1.0.0", "2026-10-01"))
]


def issue(number, title, body="", labels=(), **extra):
    labels = [{"name": name} for name in labels]
    return {
        "number": number,
        "title": title,
        "body": body,
        "labels": labels,
        "state": "open",
    } | extra


def form(version="_No response_", **answers):
    answers = {name.replace("_", " "): text for name, text in answers.items()}
    answers["Skill version"] = version
    return "\n\n".join(f"### {name}\n\n{text}" for name, text in answers.items())


class Files(unittest.TestCase):
    """The forms, the workflows and the script refer to each other by name."""

    def test_labels_exist_and_are_valid(self):
        used = {name for form in FORMS.values() for name in form["labels"]}
        used |= {
            name for choices in triage_issue.ANSWER_LABELS.values() for name in choices.values()
        }
        workflows = ROOT / ".github/workflows"
        decisions = re.search(r"fromJSON\('(\[.*?\])'\)", (workflows / "issues.yml").read_text())
        used |= set(json.loads(decisions[1]))
        stale = yaml.safe_load((workflows / "stale.yml").read_text())
        for step in stale["jobs"]["stale"]["steps"]:
            for key in ("only-issue-labels", "exempt-issue-labels", "stale-issue-label"):
                used |= set(filter(None, step.get("with", {}).get(key, "").split(",")))
        self.assertEqual(used - LABELS.keys(), set())
        for name, label in LABELS.items():
            with self.subTest(label=name):
                self.assertRegex(label["color"], r"^[0-9a-f]{6}$")
                self.assertTrue(0 < len(label["description"]) <= 100)

    def test_answers_match_the_forms(self):
        options = {}
        for content in FORMS.values():
            fields = {item["attributes"].get("label"): item for item in content["body"]}
            self.assertIn(triage_issue.VERSION_FIELD, fields)
            self.assertIn("needs triage", content["labels"])
            for name, item in fields.items():
                if item["type"] == "dropdown":
                    options.setdefault(name, set()).update(item["attributes"]["options"])
        for field, choices in triage_issue.ANSWER_LABELS.items():
            self.assertLessEqual(choices.keys(), options[field], field)


class Text(unittest.TestCase):
    def test_set_version(self):
        body = (
            "### A\r\n\r\ntext\r\n\r\n### Skill version\r\n\r\n_No response_\r\n\r\n### B\r\n\r\nx"
        )
        filled = triage_issue.set_version(body, r"1.2.3 \1")
        self.assertEqual(
            triage_issue.sections(filled), {"A": "text", "Skill version": r"1.2.3 \1", "B": "x"}
        )
        plain = triage_issue.set_version("No form", "1.2.3")
        self.assertEqual(plain, "No form\n\n### Skill version\n\n1.2.3\n")
        self.assertEqual(triage_issue.set_version("", "1"), "### Skill version\n\n1\n")

    def test_duplicates(self):
        new = issue(
            9,
            "check.py fails with duplicate headings",
            form(Steps="Run check.py README.md where the document has a duplicate heading"),
        )
        others = [
            issue(1, "check.py fails on duplicate headings", form(Steps="x")),
            issue(
                2,
                "Wrong anchor",
                form(Steps="Run check.py README.md, the document has a duplicate heading"),
            ),
            issue(3, "check.py fails on a symlink", form(Steps="Link docs and run")),
            issue(4, "Support GitLab CI", form(Steps="Please add rules for GitLab")),
            issue(5, new["title"], pull_request={}),
            issue(10, new["title"]),
        ]
        found = triage_issue.find_duplicates(new, others)
        self.assertEqual({other["number"] for other in found}, {1, 2})
        self.assertEqual(triage_issue.find_duplicates(issue(9, "Bug"), [issue(1, "Bug")]), [])


class Handle(unittest.TestCase):
    def run_triage(self, action, current, others=(), comments=()):
        """Return the changes sent to GitHub as {(method, path): fields}."""
        self.calls = {}

        def api(path, method="GET", **fields):
            if method != "GET":
                self.calls[method, path] = fields
                return None
            if path.startswith("releases"):
                return RELEASES
            return list(comments if "/comments" in path else others)

        with (
            mock.patch.object(triage_issue, "api", api),
            mock.patch.object(triage_issue.subprocess, "run") as self.gh,
        ):
            triage_issue.handle(action, current)
        return self.calls

    def labels(self, number=9):
        return set(self.calls["PUT", f"issues/{number}/labels"]["labels"])

    def test_empty_version_becomes_the_latest(self):
        body = form(Component="check.py", Impact="Minor or cosmetic")
        calls = self.run_triage("opened", issue(9, "Typo", body, ["bug", "needs triage"]))
        self.assertIn("1.10.0 (latest release, filled in", calls["PATCH", "issues/9"]["body"])
        self.assertEqual(
            self.labels(),
            {"bug", "needs triage", "area: scripts", "impact: low", "version: 1.10.0"},
        )
        self.assertIn("Released on 2026-12-01", self.gh.call_args.args[0])
        self.assertNotIn(("POST", "issues/9/comments"), calls)

    def test_old_and_unknown_versions_get_a_comment(self):
        calls = self.run_triage("opened", issue(9, "Typo", form("v1.9.0")))
        self.assertNotIn(("PATCH", "issues/9"), calls)
        self.assertIn("version: 1.9.0", self.labels())
        self.assertIn("1.10.0 (2026-12-01)", calls["POST", "issues/9/comments"]["body"])

        for version in ("7.7.7", "main @everyone"):
            calls = self.run_triage("opened", issue(9, "Typo", form(version)))
            self.assertEqual(self.labels(), {"needs triage"})
            comment = calls["POST", "issues/9/comments"]["body"]
            self.assertIn("not a released version", comment)
            self.assertNotIn("everyone", comment)

    def test_edit_updates_labels_and_the_comment(self):
        labels = [
            "needs triage",
            "impact: high",
            "version: 1.9.0",
            "area: guidance",
            "possible duplicate",
        ]
        bot = {"id": 5, "user": {"login": "github-actions[bot]"}, "body": triage_issue.MARKER}
        edited = issue(9, "Typo", form("1.10.0", Impact="Minor or cosmetic"), labels)
        calls = self.run_triage("edited", edited, comments=[bot])
        self.assertEqual(
            self.labels(), {"needs triage", "impact: low", "version: 1.10.0", "area: guidance"}
        )
        self.assertIn(("DELETE", "issues/comments/5"), calls)
        # After triage the labels belong to the maintainer.
        self.assertEqual(self.run_triage("edited", issue(9, "Typo", form(), ["confirmed"])), {})

    def test_duplicate_is_only_a_hint(self):
        title = "check.py ignores nested directories"
        calls = self.run_triage(
            "opened", issue(9, title, form("1.10.0")), [issue(3, title, form())]
        )
        self.assertIn("possible duplicate", self.labels())
        self.assertIn("#3 (open)", calls["POST", "issues/9/comments"]["body"])
        self.assertNotIn(("PATCH", "issues/9"), calls)

    def test_status(self):
        cases = (
            ("labeled", ["needs triage", "needs info", "confirmed"], {}, {"confirmed"}),
            ("labeled", ["needs triage", "needs info"], {}, {"needs info"}),
            ("reopened", ["bug", "duplicate"], {}, {"bug", "needs triage"}),
            ("closed", ["bug", "needs triage"], {"state_reason": "completed"}, {"bug"}),
            ("closed", ["possible duplicate"], {"state_reason": "duplicate"}, {"duplicate"}),
            ("created", ["bug", "needs info", "stale"], {}, {"bug", "needs triage"}),
        )
        for action, before, extra, after in cases:
            with self.subTest(action=action, before=before):
                self.run_triage(action, issue(9, "x", labels=before, **extra))
                self.assertEqual(self.labels(), after)

    def test_author_reopens_an_expired_issue(self):
        calls = self.run_triage("created", issue(9, "x", labels=["stale"], state="closed"))
        self.assertEqual(calls["PATCH", "issues/9"], {"state": "open"})
        # Closed by a maintainer: stays closed.
        closed = issue(9, "x", labels=["needs info"], state="closed")
        self.assertEqual(self.run_triage("created", closed), {})


if __name__ == "__main__":
    unittest.main()
