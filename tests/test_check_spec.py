import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".github/scripts"))

import check_spec  # noqa: E402

OLD, NEW = "a" * 40, "b" * 40


def report(status="ahead", *files):
    files = [{"filename": name} for name in files]
    return check_spec.report(OLD, {"status": status, "files": files, "commits": [{"sha": NEW}]})


class CheckSpec(unittest.TestCase):
    def test_nothing_to_review(self):
        self.assertEqual(
            check_spec.report(OLD, {"status": "identical", "files": [], "commits": []}), ""
        )
        self.assertEqual(report("ahead", "docs/clients.mdx"), "")

    def test_changed_specification(self):
        text = report("ahead", "docs/specification.mdx", "README.md")
        self.assertIn("`docs/specification.mdx`", text)
        self.assertIn(f"compare/{OLD}...{NEW}", text)
        self.assertNotIn("README.md", text)

    def test_renamed_specification(self):
        file = {"filename": "spec.md", "previous_filename": "docs/specification.mdx"}
        comparison = {"status": "ahead", "files": [file], "commits": [{"sha": NEW}]}
        self.assertIn("docs/specification.mdx", check_spec.report(OLD, comparison))

    def test_commit_outside_upstream_history(self):
        for status in ("diverged", "behind"):
            self.assertIn("not in the history", report(status))

    def test_truncated_file_list(self):
        self.assertIn("more than 300", report("ahead", *["x"] * 300))

    def test_reviewed_commit_is_a_full_sha(self):
        self.assertRegex(check_spec.reviewed_commit(ROOT), r"^[0-9a-f]{40}$")


if __name__ == "__main__":
    unittest.main()
