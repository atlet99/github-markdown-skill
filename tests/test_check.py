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
            "**Важно:**текст": "bold: ** stays",
            "x **жирный **y": "bold: ** stays",
            "**`Session`**은 x": "bold: ** stays",
            "Use <name> here": "html: <name> disappears",
            "- a\n\n    Use <name>": "html: <name> disappears",
            "text\n    Use <name>": "html: <name> disappears",
            "List<String> x": "html: <String> disappears",
            "| a | b |\n|---|---|\n| 1 | 2 |\nafter": "table: this line becomes a row",
            "- [] a": "task list:",
            "- [ ]a": "task list:",
            "-[ ] a": "task list:",
            "see [a][none]": "link: [none] is not defined",
            "[a](my file.md)": "link: a space in the address",
            "(a)[https://a.b]": "link: the brackets are swapped",
            "<details>\n<summary>S</summary>\n\nx\n\n</details>\n**y**": "after </details>",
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
            "<center>\n\nx\n\n</center>": "html: <center> is removed",
            '<p align="center">\n\n**x**\n\n</p>': "html: an empty line ends <p align>",
            '<p align="center">\n  <b>x</b>\n\n  <i>y</i>\n</p>': "html: an empty line ends",
            '<p align="center">\n[a](https://a.b)\n</p>': "html: Markdown stays text",
            '<div align="center">\n# A\n</div>': "html: Markdown stays text",
            '<div align="center">\n\n> [!NOTE]\n> x\n\n</div>': "alert: does not work",
            "![a](https://a.b/c.png =80x80)": "image: Markdown has no size",
            "```math\na & b \\\\\n\\hline\nc & d\n```": "math: GitHub adds a backslash",
            "```math\nA @>>> B \\\\\n@VVV @VVV\n```": "math: GitHub adds a backslash",
            "```math\na \\tag{1}\n```": "warning: math: Chrome does not draw \\tag",
            "$`\\boxed{x}`$": "warning: math: Chrome does not draw \\boxed",
            "$x \\in \\mathbb{R}$": "warning: math: Chrome shows a plain letter",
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
            "**a (b)** c, **d**. **e.** f **«g»** и **`h`**, 2 ** 3 and \\**",
            "**a\nb** and **c**",
            "`a\nb <x> [^1] **` c",
            "- a\n\n  `b <x>\n  <y>` c",
            "text\n\n    Foo<T> **a **b\n\n    Foo<T>",
            "- a\n\n      run <name>\n\n  b",
            "`<name>` \\<name> <https://a.b> <T, U> <kbd>a</kbd> <my-tag>x</my-tag>",
            "| a | b |\n|---|---|\n| 1 | 2 |\n- c",
            "[a][B c] x[0][1] [Tools][Bug] y\n\n[b C]: https://a.b",
            "- [ ] a\n- [x] b\n- [x](https://a.b)\n- [x]: y",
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
            '<div align="center">\n\n**x**\n\n</div>\n\n> [!NOTE]\n> x',
            '<p align="center">\n  <b>x</b>\n  <!-- y -->\n  <i>z</i>\n</p>\n\n**x**',
            "| <div>a | b |\n|---|---|\n| 1 | 2 |\n\n> [!NOTE]\n> x",
            '<p align="center">\n  <b>x</b>\n<p>\n\n<p align="center">\n  y\n</p>',
            '<p align="center">\n| <a href="https://a.b">x</a> |\n</p>',
            '<p align="center"><b>x</b></p>\n\n**x**\n\n<p align="center">\n\n</p>',
            "```math\na & b \\\\ \\hline\nc & d \\cr\n\\hline\n\\text{\u211d}\n```",
        )
        for text in cases:
            with self.subTest(text=text):
                self.assertEqual(self.check(text), [])

    def test_comment(self):
        long = "This sentence is wrapped at eighty columns, as people do in files and commits"
        cases = {
            "Closes #1, #2": "comment: only the first issue",
            "fixes #1 and #2": "comment: only the first issue",
            "[a](docs/guide.md)": "comment: docs/guide.md is relative",
            "Thanks @octocat": "comment: @octocat notifies",
            "Use @types/node": "comment: @types/node notifies",
            f"{long}\nand go on": "comment: this newline is shown",
            "Fix\\n\\n## Why": "newline: ",
            "x" * 65537: "comment: longer than",
        }
        path = self.root / "body.md"
        for text, expected in cases.items():
            with self.subTest(text=text[:40]):
                path.write_text(text)
                found = [message for _, _, message in script.check_file(str(path), True)]
                self.assertTrue(any(expected in item for item in found), found)
                self.assertFalse(any("comment:" in item for item in self.check(text)))
        path.write_text(
            "Closes #1, closes #2\n\n`@types/node` a@b.com ![a](shots/a.png) [b](../blob/main/b.md)\n\n"
            f'[c](https://a.b)\n\n{long}.\nprints `a\\n\\nb`, or "c\\n\\n"\n'
        )
        self.assertEqual(script.check_file(str(path), True), [])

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
        self.assertEqual(run("--comment"), 2)
        self.check("Closes #1, #2")
        self.assertEqual(run(self.root), 0)
        self.assertEqual(run("--comment", self.root), 1)
        self.check("[a](none.md)")
        self.assertEqual(run(self.root), 1)


if __name__ == "__main__":
    unittest.main()
