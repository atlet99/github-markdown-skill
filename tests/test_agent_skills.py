import tempfile
import unittest
from pathlib import Path

import agent_skills

GOOD = "name: my-skill\ndescription: Does a thing. Use when asked."


def check(front=GOOD, body="Do it.", directory="my-skill", files=None, raw=None):
    with tempfile.TemporaryDirectory() as tmp:
        skill = Path(tmp) / directory
        skill.mkdir()
        text = f"---\n{front}\n---\n{body}\n" if raw is None else raw
        for name, content in {"SKILL.md": text, **(files or {})}.items():
            path = skill / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        return agent_skills.check(skill)


def named(name, directory=None):
    return {"front": GOOD.replace("my-skill", name), "directory": directory or name}


class AgentSkills(unittest.TestCase):
    def test_valid(self):
        full = (
            f"{GOOD}\nlicense: MIT\ncompatibility: Needs git\n"
            'allowed-tools: Bash(git:*) Read\nmetadata:\n  author: me\n  version: "1.0"'
        )
        for case in (
            {},
            {"front": full},
            {"front": f"{GOOD}\ncompatibility: {'x' * 500}"},
            {"front": f"name: my-skill\ndescription: Use {'x' * 1020}"},
            named("a" * 64),
            {
                "body": "Read `references/a.md`, then run `scripts/run.sh`. [A](references/a.md)",
                "files": {
                    "references/a.md": "See [docs](https://github.com/x) and [below](#below).",
                    "scripts/run.sh": "echo 'Usage: run.sh'",
                },
            },
        ):
            with self.subTest(case=case):
                self.assertEqual(check(**case), [])

    def test_invalid(self):
        cases = {
            "must start with frontmatter": {"raw": "# No frontmatter"},
            "between two ---": {"raw": "---\nname: my-skill\n"},
            "must not contain ---": {"front": GOOD + "\nlicense: a --- b"},
            "invalid YAML": {"front": "name: my-skill\ndescription: Use when: asked"},
            "must be a mapping": {"front": "- a\n- b"},
            "duplicate keys": {"front": GOOD + "\nname: my-skill"},
            "anchors, tags": {"front": GOOD + "\nmetadata: {a: b}"},
            "unknown frontmatter field: version": {"front": GOOD + "\nversion: 1"},
            "name is required": {"front": "description: Use it"},
            "description is required": {"front": "name: my-skill"},
            "name must be a non-empty string": {"front": GOOD.replace("my-skill", "12")},
            "name has 65": named("a" * 65),
            "must match the directory": named("my-skill", "other"),
            "description must be a non-empty string": {"front": 'name: my-skill\ndescription: " "'},
            "description has 1025": {"front": f"name: my-skill\ndescription: Use {'x' * 1021}"},
            "when to use": {"front": "name: my-skill\ndescription: Helps with PDFs."},
            "compatibility has 501": {"front": f"{GOOD}\ncompatibility: {'x' * 501}"},
            "compatibility must be": {"front": f'{GOOD}\ncompatibility: ""'},
            "allowed-tools must be": {"front": f"{GOOD}\nallowed-tools:\n  - Read"},
            "metadata must be a mapping": {"front": f"{GOOD}\nmetadata: text"},
            "values must be strings": {"front": f"{GOOD}\nmetadata:\n  version: 1.0"},
            "no instructions": {"body": ""},
            "under 500 lines": {"body": "x\n" * 500},
            "about 5000 tokens": {"body": "word " * 4000},
            "does not exist": {"body": "Read `references/a.md`."},
            "relative to the skill root": {"body": "[a](../a.md)"},
            "does not mention references/a.md": {"files": {"references/a.md": "x"}},
            "must not wait for input": {
                "body": "`scripts/a.sh`",
                "files": {"scripts/a.sh": "read -r answer"},
            },
            "--help must print": {"body": "`scripts/a.sh`", "files": {"scripts/a.sh": "exit 1"}},
        }
        for message, case in cases.items():
            with self.subTest(message=message):
                self.assertTrue(any(message in error for error in check(**case)), check(**case))

    def test_invalid_names(self):
        for name in ("My-Skill", "-my", "my-", "my--skill", "my_skill", "навык"):
            with self.subTest(name=name):
                self.assertTrue(any("name may contain" in e for e in check(**named(name))))

    def test_missing_or_misnamed_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "skill.md").write_text(f"---\n{GOOD}\n---\nDo it.\n", encoding="utf-8")
            self.assertIn("has no SKILL.md", agent_skills.check(Path(tmp))[0])


if __name__ == "__main__":
    unittest.main()
