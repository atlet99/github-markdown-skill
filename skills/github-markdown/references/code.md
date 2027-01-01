# Code: inline and in blocks

What GitHub does with code, including what its documentation does not mention. Everything marked *tested* was rendered with GitHub's Markdown API or on a file page of github.com on 2027-01-02. Sources: [code blocks](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-and-highlighting-code-blocks), [languages](https://github.com/github-linguist/linguist/blob/main/lib/linguist/languages.yml).

Contents: [which form](#which-form), [inline code](#inline-code), [blocks](#blocks), [languages](#languages), [diff](#showing-a-change), [colored output](#colored-terminal-output), [links and emphasis inside code](#links-and-emphasis-inside-code), [tables](#code-in-a-table), [pointing at real code](#pointing-at-real-code)

## Which form

| To show | Use |
|---|---|
| A name, flag, path, value or key in a sentence | Inline code |
| Anything to copy, or longer than about half a line | A block |
| A change to existing code | A `diff` block |
| A change proposed in a review | A `suggestion` block |
| Code that already lives in the repository | A permalink to its lines |
| A key to press | `<kbd>Ctrl</kbd> + <kbd>C</kbd>` |
| Output of a program in a sentence | `<samp>done</samp>`, or inline code |

## Inline code

- A backtick inside: use two outside, with spaces. ``` `` `code` `` ``` shows `` `code` ``. One space on each side is removed.
- Nothing works inside: no links, mentions, emoji, math or HTML entities. That makes it the way to write `@types/node`, `#123`, `List<String>` or `:tada:` literally.
- No backslash escapes either: `` `\*` `` shows the backslash. The only exception is `\|` in a table.
- Emphasis and links go outside: `` **`name`** ``, `` [`run()`](src/run.py) `` (*tested*).
- In comments a color gets a sample next to it: `` `#0969DA` ``, `` `rgb(9, 105, 218)` ``, `` `hsl(212, 92%, 45%)` ``. Only these forms and without spaces around: `#fff` gives none (*tested*). In files there is no sample.

## Blocks

- Use fences, not four spaces: an indented block has no language, and in a list it needs eight spaces.
- The opening fence takes the language and nothing else. A title or line numbers such as `js title="a.js" {1,3}` are ignored (*tested*), so put the file name in the sentence above.
- A backtick anywhere after the opening fence destroys the block (*tested*). Use `~~~` for the fence then.
- In a list, indent the fence to the text of the item: 2 spaces under `- `, 3 under `1. `. With less, the list ends and the next number starts a new one (*tested*).
- A fence indented by four or more spaces outside a list is shown literally (*tested*).
- To show a fence, use a longer one outside:

  `````markdown
  ````markdown
  ```bash
  make test
  ```
  ````
  `````

- One block, one thing to copy: GitHub adds a copy button that takes the whole block.

## Languages

The word after the fence is a name, alias or file extension from Linguist, in any case. An unknown word is harmless: the code stays plain.

| For | Write | Note (*tested*) |
|---|---|---|
| Commands to copy | `bash`, `powershell` | Without prompts |
| A session with prompts and output | `console` | What exactly gets color varies. `pycon` for Python |
| JSON with comments | `jsonc` | |
| HTTP request or response | `http` | |
| File with environment variables | `dotenv` | |
| Dockerfile | `dockerfile` | `docker` is unknown |
| Plain text, output, file trees | `text` | `plaintext` is unknown, with the same look |

These also exist and are rarely used: `regex`, `gitignore`, `codeowners`, `ssh-config`, `crontab`, `ebnf`, `csv`.

`mermaid`, `geojson`, `topojson`, `stl` and `math` are drawn instead of shown. To show their source, put the block in a longer `markdown` fence.

## Showing a change

````markdown
```diff
@@ settings.py @@
- timeout = 10
+ timeout = 30
! changed line
# comment
```
````

`-` is red, `+` is green, and lines with `@@`, `#` or an exclamation mark have colors of their own (*tested*). The marker must be the first character of the line. The language of the code is not highlighted at the same time. This is for showing code, not for coloring prose.

## Colored terminal output

An `ansi` block shows the escape codes of a terminal as colors (*tested*, also on a file page). GitHub's documentation does not mention it, so it may change. The block needs the real escape character, U+001B, which copying from a terminal window loses: write the output to a file, for example with `ls --color=always > out.txt`. Use text colors and bold; a colored background can hide the text (*tested*). Without color the text must still make sense.

## Links and emphasis inside code

Markdown does nothing inside a fence, but HTML does (*tested*):

```html
<pre><code>name: <b>my-tool</b>
uses: <a href="docs/actions.md">owner/action</a>
<del>old: 1</del>
<ins>new: 2</ins>
</code></pre>
```

There is no highlighting then. Write `<` as `&lt;` and `&` as `&amp;`. In a sentence, `<code>x<sub>i</sub></code>` works the same way.

## Code in a table

A fence does not work in a Markdown table. Three ways out, best first:

1. Short code: inline, with `\|` for a pipe.
2. Several lines: `<pre lang="js">let a = 1&#10;let b = 2</pre>` in the cell, highlighted (*tested*). The line break is `&#10;`: with a language or `<code>` inside, `<br>` disappears and the lines run together.
3. Two versions side by side: an HTML table with fences, with blank lines around each of them (*tested*):

````markdown
<table>
<tr><th>Before</th><th>After</th></tr>
<tr><td>

```js
var a = 1
```

</td><td>

```js
const a = 1
```

</td></tr>
</table>
````

It is narrow on a phone, so keep the lines short, or use a `diff` block.

## Pointing at real code

- In an issue, pull request or discussion, a permalink on a line of its own shows the code itself, if it is in the same repository: `https://github.com/OWNER/REPO/blob/FULL_SHA/src/run.py#L10-L20`. Use the commit SHA: with a branch the lines move.
- A `suggestion` block in a review comment replaces the selected lines, so it must contain the complete new lines with their indentation. If they contain a fence, use a longer one outside.
