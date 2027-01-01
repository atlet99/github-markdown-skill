"""The expected results were compared with GitHub's own renderer: `gh api markdown`."""

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills/github-markdown/scripts"))

import check as script  # noqa: E402

ANCHORS = {
    "🚀 Quick Start": "-quick-start",
    "⚙️ Config": "\ufe0f-config",
    "a--b  c": "a--b--c",
    "x [link](http://a.b) `q.r`": "x-link-qr",
    "C++ / C#": "c--c",
    "Это — тест": "это--тест",
    "snake_case *it* **b**": "snake_case-it-b",
    "हिन्दी": "हिन्दी",
    "a <b>x</b> y": "a-x-y",
    "Q&amp;A": "qa",
    "v1.2.3": "v123",
    "~~old~~ new": "old-new",
    ":tada: Party": "tada-party",
    "`a_b` and _c d_": "a_b-and-c-d",
}


class Check(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        (self.root / ".git").mkdir()
        (self.root / "docs").mkdir()
        (self.root / "docs/guide.md").write_text('# Guide\n\n## Set up\n\n<a name="own"></a>\n')

    def check(self, text, name="README.md"):
        path = self.root / name
        path.write_text(text, encoding="utf-8")
        return [f"{severity}: {message}" for _, severity, message in script.check_file(str(path))]

    def test_anchors(self):
        for text, anchor in ANCHORS.items():
            with self.subTest(text=text):
                self.assertEqual(script.slug(text), anchor)

    def test_bad(self):
        cases = {
            "> [!NOTE] Title\n> x": "alert: the text",
            "> [!INFO]\n> x": "alert: unknown type",
            "- a\n\n  > [!NOTE]\n  > x\n\n- > [!TIP]\n  > y": "alert: does not work",
            "<details>\n<summary>S</summary>\n\n> [!NOTE]\n> x\n\n</details>": "alert: does not work",
            "> [!NOTE]\n> x\n\n> [!TIP]\n> y": "alert: directly follows",
            "<details>\n<summary>S</summary>\n**x**\n</details>": "details: needs a blank line",
            "| a | b |\n|---|\n| 1 | 2 |": "table: the header",
            "| a | b |\n|---|---|\n| `x|y` | 2 |": "table: extra cells",
            "# A\n\n### B": "heading: level 3",
            "##No space": "heading: needs a space",
            "```bash\nx": "code block is not closed",
            "a[^1]": "footnote: [^1]",
            "- a\n\n  text\n\n  > [!NOTE]\n  > x": "alert: does not work",
            "1. a\n\n   > [!NOTE]\n   > x": "alert: does not work",
            "---\ntitle: x\n---\n\n[a](#title-x)": "link: no heading or anchor #title-x",
            "---\ntitle: x\n---\n\n# A\n\n[a](none.md)": "link: none.md does not exist",
            "> <details>\n> <summary>S</summary>\n> **x**\n> </details>": "details: needs a blank line",
            "```mermaid\nflowchart LR\n  a --x|f(x)| b\n```": "mermaid: put this label",
            "![](https://github.com/a.png)": "image: no alt text",
            '<img src="https://github.com/a.png">': "image: no alt text",
            "[a](docs/none.md)": "link: docs/none.md does not exist",
            "[a](docs/Guide.md)": "link: docs/Guide.md",
            "[a](/none.md)": "link: /none.md does not exist",
            "[a][b]\n\n[b]: none.md": "link: none.md does not exist",
            "[![a](none.svg)](https://github.com)": "link: none.svg does not exist",
            '<source srcset="none.svg">': "link: none.svg does not exist",
            "[a](docs/guide.md#nope)": "link: no heading or anchor #nope",
            "[a](#nope)": "link: no heading or anchor #nope",
            "```\nx\n```": "code block: no language",
            "a $\\{x\\}$ b": "math: Markdown removes",
            "$50\\%$": "math: Markdown removes",
            "$$a \\\\ b$$": "math: Markdown removes",
            "$$\na\\,b\n$$": "math: Markdown removes",
            "$$\nx\n+ y\n$$": "math: an empty line or a list marker",
            "$$\nx\n\ny\n$$": "math: an empty line or a list marker",
            "```math\n\\operatorname{argmin} x\n```": "math: GitHub does not support \\operatorname",
            "$`\\bm{x}`$": "math: GitHub does not support \\bm",
            "$\\href{a}{b}$": "math: GitHub does not support \\href",
            "```mermaid\nflowchart LR\n  a --> end\n```": "mermaid: a node cannot be named end",
            "```mermaid\nflowchart LR\n  a[f(x)] --> b\n```": "mermaid: put this label",
            '```mermaid\nflowchart LR\n  a[say "hi"] --> b\n```': "mermaid: put this label",
            '```mermaid\nflowchart LR\n  a["$$x$$"] --> b\n```': "mermaid: math in a label",
            "```mermaid\nflowchart LR\n  a --> style\n```": "mermaid: a node cannot be named style",
            "```mermaid\nflowchart LR\n  a[/src/app] --> b\n```": "mermaid: put this label",
            "```mermaid\nflowchart LR\n  a{f(x)} --> b\n```": "mermaid: put this label",
            "```mermaid\nflowchart LR\n  a[x {y}] --> b\n```": "mermaid: put this label",
            "```mermaid\nflowchart LR\n  a -->|f(x)| b\n```": "mermaid: put this label",
            "```math\na<b\n```": "math: < before a letter",
            "text\n$$\nx\n$$": "math: $$ needs an empty line",
            '| a |\n|---|\n| <pre lang="js">a<br>b</pre> |': "code: <br> disappears",
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                found = self.check(text)
                self.assertTrue(any(expected in item for item in found), found)

    def test_good(self):
        cases = (
            "> [!NOTE]\n> x\n\ntext\n\n> [!TIP]\n>\n> - y",
            "<details>\n<summary>S</summary>\n\n**x**\n\n</details>",
            "| a | b |\n| :-- | --: |\n| `x\\|y` | 2 |\n| 1 |",
            "a[^1]\n\n[^1]: x",
            "# A\n\n# A\n\n[a](#a-1)",
            "Title\n=====\n\n[a](#title)",
            "[a](docs/guide.md#set-up) [b](/docs/guide.md#own) [c](docs) [d](../../issues)",
            "[a](<docs/guide.md>) [b](docs/guide.md?plain=1#L3-L5)",
            "````markdown\n```text\n[a](none.md)\n```\n> [!INFO]\n````",
            "1. a\n\n   ```text\n   [a](none.md)\n   ```\n\n2. b",
            "`[a](none.md)` ``[^1] ` ``",
            "<!-- [a](none.md)\n> [!INFO]\n-->\ntext",
            '<img src="https://github.com/a.png" alt="">',
            "---\n\ntext\n\n---",
            "---\ntitle: x\n# note\n---\n\n# A\n\n## B",
            "> a[^1]\n>\n> [^1]: x",
            "- a[^1]\n\n  [^1]: x",
            "> <details>\n> <summary>S</summary>\n>\n> **x**\n>\n> </details>",
            "$$\nx\n$$\n$$\ny\n$$",
            "1. a\n\ntext\n\n  > [!NOTE]\n  > x",
            "`a\u2028[^x]b` `a\x0c[^x]b`",
            "```mermaid\nflowchart LR\n  a -->|no| b[x] -->|Two| c{y} --o|max| d(z)\n```",
            "from $5 to $10, `$HOME`, $PATH and \\$5",
            "$x^2$, ($`\\{a\\} \\\\ b`$) and $\\frac{1}{2}$",
            "$$\n\\begin{matrix}\na & b \\\\\nc & d\n\\end{matrix}\n$$",
            "```math\nx\\,y = \\{1\\}\n\n+ \\mathop{\\mathrm{argmin}}\n```",
            "```bash\necho $$ \\def\n```",
            '```mermaid\nflowchart LR\n  subgraph s [A]\n    a["f(x)"] --> b[(DB)]\n  end\n'
            "  b --> c([Done]) & d[x: y #1] & e[the end]\n```",
            '```mermaid\nflowchart TD\n  z[/in/] --> y[\\out\\] --> a{{x}} -->|"f(x)"| b[(DB)] -->|y| c[(DB)]\n'
            '  c --> d@{ shape: doc, label: "D" } --> class1\n  style a fill:#fff,color:#000\n```',
            "```math\na < b \\lt c<1\n```\n\n$`a<b`$",
            '| a |\n|---|\n| <pre lang="js">a&#10;b</pre> |\n| <pre>a<br>b</pre> |',
        )
        for text in cases:
            with self.subTest(text=text):
                self.assertEqual(self.check(text), [])

    def test_exit_codes(self):
        def run(*arguments):
            with (
                contextlib.redirect_stdout(io.StringIO()),
                contextlib.redirect_stderr(io.StringIO()),
            ):
                return script.main([str(argument) for argument in arguments])

        self.assertEqual(run(self.root), 0)
        self.assertEqual(run(), 2)
        self.assertEqual(run(self.root / ".git"), 2)
        self.assertEqual(run(self.root / "none.md"), 1)
        self.check("[a](none.md)")
        self.assertEqual(run(self.root), 1)


if __name__ == "__main__":
    unittest.main()
