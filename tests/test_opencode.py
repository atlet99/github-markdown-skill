import json
import shutil
import subprocess
import unittest
from pathlib import Path

import agent_skills

ROOT = Path(__file__).resolve().parent.parent
# Stands in for OpenCode: runs setup() and prints the skills it registers.
HOST = """
const { default: plugin } = await import(process.argv[1]);
const skills = new Map(JSON.parse(process.argv[2]).map((id) => [id, { id }]));
const editor = { get: (id) => skills.get(id), add: (skill) => skills.set(skill.id, skill) };
await plugin.setup({ skill: { transform: async (change) => change(editor) } });
console.log(JSON.stringify({ id: plugin.id, skills: [...skills.values()] }));
"""


@unittest.skipUnless(shutil.which("node"), "needs Node.js")
class OpenCodePlugin(unittest.TestCase):
    def load(self, *existing):
        command = ["node", "--input-type=module", "-e", HOST]
        arguments = [(ROOT / "opencode.js").as_uri(), json.dumps(existing)]
        result = subprocess.run(  # noqa: S603 - our own plugin
            [*command, *arguments], check=True, capture_output=True, text=True
        )
        return json.loads(result.stdout)

    def test_registers_the_skill(self):
        path = ROOT / "skills/github-markdown/SKILL.md"
        fields, _ = agent_skills.parse(path.read_text(encoding="utf-8"))
        loaded = self.load()
        self.assertEqual(loaded["id"], "github-markdown-skill")
        (skill,) = loaded["skills"]
        self.assertEqual(skill["id"], fields["name"])
        self.assertEqual(skill["description"], fields["description"])
        self.assertEqual(Path(skill["path"]), path)
        self.assertTrue(skill["content"].lstrip().startswith("# GitHub Markdown"))

    def test_keeps_the_copy_of_the_user(self):
        self.assertEqual(self.load("github-markdown")["skills"], [{"id": "github-markdown"}])


if __name__ == "__main__":
    unittest.main()
