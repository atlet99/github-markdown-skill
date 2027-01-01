"""Run: python -m unittest discover -s tests"""

import contextlib
import datetime
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / ".github/scripts"))

import resolve_action as script

OLD, NEW, OTHER = "a" * 40, "b" * 40, "c" * 40


class Resolver(unittest.TestCase):
    def setUp(self):
        self.tags = {"v1.0.0": OLD, "v1.1.0": NEW, "v1": NEW, "v2.0.0-rc.1": OTHER}
        self.vulnerable = set()
        self.ages = {"v1.0.0": 100, "v1.1.0": 50}
        self.api_error = None
        for name, fake in (("list_tags", lambda repo: self.tags), ("api", self.api)):
            patch = mock.patch.object(script, name, fake)
            patch.start()
            self.addCleanup(patch.stop)

    def api(self, path):
        if self.api_error:
            raise script.Unchecked(self.api_error)
        if path.startswith("advisories?"):
            hit = "type=reviewed" in path and any(f"%40{v}" in path for v in self.vulnerable)
            return [{"ghsa_id": "GHSA-test", "withdrawn_at": None}] if hit else []
        age = self.ages.get(path.rsplit("/", 1)[1])
        if age is None:
            return None
        published = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=age)
        return {"published_at": published.strftime("%Y-%m-%dT%H:%M:%SZ"), "immutable": True}

    def run_script(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            status = script.main(list(argv))
        return status, out.getvalue().strip(), err.getvalue()

    def test_newest_stable_version(self):
        status, out, _ = self.run_script("o/r/sub")
        self.assertEqual((status, out), (0, f"uses: o/r/sub@{NEW} # v1.1.0"))

    def test_vulnerable_version_is_skipped(self):
        self.vulnerable = {"1.1.0"}
        status, out, err = self.run_script("o/r")
        self.assertEqual((status, out), (0, f"uses: o/r@{OLD} # v1.0.0"))
        self.assertIn("GHSA-test", err)

    def test_vulnerable_version_is_refused_when_asked_for(self):
        self.vulnerable = {"1.1.0"}
        status, out, _ = self.run_script("o/r@v1.1.0")
        self.assertEqual((status, out), (1, ""))

    def test_fresh_release_waits(self):
        self.ages["v1.1.0"] = 1
        self.assertIn(OLD, self.run_script("o/r")[1])

    def test_fresh_release_is_used_when_the_older_one_is_vulnerable(self):
        self.ages["v1.1.0"] = 1
        self.vulnerable = {"1.0.0"}
        status, out, err = self.run_script("o/r")
        self.assertEqual((status, out), (0, f"uses: o/r@{NEW} # v1.1.0"))
        self.assertIn("WARNING", err)

    def test_api_failure_is_reported(self):
        self.api_error = "HTTP 403"
        status, out, err = self.run_script("o/r")
        self.assertEqual((status, out), (2, f"uses: o/r@{NEW} # v1.1.0"))
        self.assertIn("not checked", err)

    def verify(self, *lines):
        with tempfile.TemporaryDirectory() as directory:
            Path(directory, "ci.yml").write_text("\n".join(lines), encoding="utf-8")
            return self.run_script("--verify", directory)

    def test_verify_accepts_correct_pins(self):
        status, out, err = self.verify(
            f"- uses: o/r@{NEW} # v1.1.0", f"`o/r/sub@{OLD} # v1.0.0`", "- uses: $/x"
        )
        self.assertEqual((status, err), (0, ""))
        self.assertTrue(out.startswith("2 pinned"))

    def test_verify_rejects_bad_pins(self):
        for line in (
            f"- uses: o/r@{OTHER} # v1.1.0",  # not what the tag points to
            f"- uses: o/r@{NEW} # v9.9.9",  # no such tag
            f"- uses: o/r@{NEW} # v1",  # not an exact version
            f"- uses: o/r@{NEW}",
        ):
            with self.subTest(line):
                self.assertEqual(self.verify(line)[0], 1)

    def test_verify_reports_advisories(self):
        self.vulnerable = {"1.0.0"}
        status, _, err = self.verify(f"- uses: o/r@{OLD} # v1.0.0", f"- uses: o/r@{NEW} # v1.1.0")
        self.assertEqual((status, err.count("UNSAFE")), (1, 1))

    def test_verify_does_not_pass_when_the_api_fails(self):
        self.api_error = "HTTP 403"
        self.assertEqual(self.verify(f"- uses: o/r@{NEW} # v1.1.0")[0], 2)


if __name__ == "__main__":
    unittest.main()
