import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".github/scripts"))

import check_docs  # noqa: E402


def repository():
    """Every watched path is unchanged; the first one is a directory."""
    answer = {"main": {"oid": "b" * 40}}
    for side in ("old", "new"):
        for index in range(len(check_docs.WATCHED)):
            answer[f"{side}{index}"] = {"oid": "1"}
        answer[f"{side}0"] = {"oid": "1", "entries": [{"name": "a.md", "oid": "1"}]}
    return answer


class CheckDocs(unittest.TestCase):
    def test_nothing_to_review(self):
        self.assertEqual(check_docs.report("ahead", repository()), "")

    def test_changed_added_and_removed(self):
        answer = repository()
        answer["new1"] = {"oid": "2"}
        answer["new0"] = {"oid": "2", "entries": [{"name": "b.md", "oid": "1"}]}
        text = check_docs.report("ahead", answer)
        self.assertIn(f"{check_docs.WATCHED[1]}>) changed", text)
        self.assertIn("/b.md>) added", text)
        self.assertIn("/a.md>) removed", text)
        self.assertIn(f'DOCS_COMMIT = "{"b" * 40}"', text)

    def test_moved_page(self):
        answer = repository()
        answer["new1"] = None
        self.assertIn("is gone", check_docs.report("ahead", answer))

    def test_commit_outside_upstream_history(self):
        self.assertIn("not in the history", check_docs.report("diverged", repository()))

    def test_query_names_every_path_twice(self):
        text = check_docs.query(check_docs.DOCS_COMMIT)
        for path in check_docs.WATCHED:
            self.assertEqual(text.count(f':{path}"'), 2, path)
        self.assertRegex(check_docs.DOCS_COMMIT, r"^[0-9a-f]{40}$")


if __name__ == "__main__":
    unittest.main()
