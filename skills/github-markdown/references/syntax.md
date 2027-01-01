# Syntax and its traps

Only what is specific to GitHub or easy to get wrong. The full grammar is in the [GFM specification](https://github.github.com/gfm/). Traps marked *tested* were rendered with GitHub's Markdown API on 2027-01-02.

Contents: [headings](#headings-and-anchors), [line breaks](#paragraphs-and-line-breaks), [lists](#lists), [tables](#tables), [code](#code), [links](#links), [images](#images), [alerts](#alerts), [collapsed sections](#collapsed-sections), [footnotes](#footnotes), [HTML](#html), [escaping](#escaping)

## Headings and anchors

`#` needs a space after it. Leave blank lines around headings.

How GitHub makes the anchor:

1. remove markup, keep the text, and make it lowercase;
2. remove everything except letters (of any alphabet), digits, spaces, `-` and `_`;
3. replace each space with `-`;
4. if the anchor is already taken, add `-1`, `-2` and so on.

| Heading | Anchor |
|---|---|
| `## Set up` | `#set-up` |
| `## C++ / C#` | `#c--c` |
| `## v1.2.3` | `#v123` |
| `## 🚀 Quick start` | `#-quick-start` |
| `## Это — тест` | `#это--тест` |

- A removed character between two spaces leaves two hyphens.
- An emoji at the start leaves a leading hyphen, and some emoji also leave an invisible character in the anchor. This is one more reason to keep emoji out of headings.
- Renaming a heading breaks links to it, also from other sites. Search for the old anchor first.
- For a stable address, put `<a name="install-linux"></a>` before the text. It does not appear in the outline.

## Paragraphs and line breaks

In a file, lines of one paragraph are joined. To break a line, end it with `\`. Two trailing spaces also work, but they are invisible and editors delete them.

In comments every newline is a break, so write each paragraph as one long line. Text wrapped at 80 columns looks ragged there. This applies to pull request descriptions made from commit messages too.

## Lists

- Indent nested content to the start of the parent's text: 2 spaces under `- `, 3 under `1. `, 4 under `10. `. With less, the nested list becomes a separate one (*tested*).
- The same holds for paragraphs and code blocks in an item. Without the indent they end the list, and numbering starts again.
- Use one marker in the whole document, normally `-`.
- Task list: `- [ ] text` and `- [x] text`. If the text starts with a parenthesis, escape it: `- [ ] \(Optional) text`. Checkboxes do not work in tables.

## Tables

```markdown
| Option | Default | Meaning |
| :--- | ---: | :---: |
| `a \| b` | 10 | Left, right and centered columns |
```

- The delimiter row must have as many cells as the header, or there is no table at all (*tested*).
- Extra cells in a row are dropped silently. Missing ones are empty.
- A cell holds one line. Use `<br>` for a break. Lists and code blocks do not fit: use a list or sections instead of the table.
- Put a blank line before the table.
- Wide tables scroll sideways on a phone. Three or four short columns are comfortable.

## Code

- Use fences, not indentation. Languages are those of [Linguist](https://github.com/github-linguist/linguist/blob/main/lib/linguist/languages.yml): `bash`, `json`, `yaml`, `diff`, `text`.
- `console` suits a session with prompts and output. Commands meant for copying go into `bash`, without prompts.
- To show a fence, use a longer one outside:

  `````markdown
  ````markdown
  ```bash
  make test
  ```
  ````
  `````

- To show a backtick in inline code, use two outside, with spaces: ``` `` `code` `` ```.
- In a review comment a `suggestion` block replaces the selected lines. Its content must be the complete new lines.

## Links

- Relative to the current file, or to the repository root with a leading `/`.
- The link text must stay on one line.
- Paths are case-sensitive on GitHub, even if they work on macOS or Windows.
- If a URL contains spaces or parentheses, put it in angle brackets: `[text](<docs/my file.md>)`.
- Plain URLs become links by themselves. Use a description as the link text anyway.
- In backticks nothing is linked.

## Images

| Where | Address of an image in the same repository |
|---|---|
| File | `docs/images/a.png` or `/docs/images/a.png` |
| Comment | `../blob/main/docs/images/a.png?raw=true` |

Use HTML to set the size. Give only the width, so that the proportions stay:

```html
<img src="docs/images/screen.png" width="600" alt="Settings page with the token field highlighted">
```

Different images for light and dark themes:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/logo-dark.svg">
  <img src="docs/images/logo-light.svg" width="400" alt="Project name">
</picture>
```

- The alt text belongs to `<img>`. Everyone sees that image if the dark one is not chosen.
- Alt text describes what the image tells, not "image of". Use `alt=""` only for pure decoration.
- A transparent image with dark text disappears in the dark theme. Make two versions or add a background.
- Status badge of a workflow, without third parties: `https://github.com/OWNER/REPO/actions/workflows/ci.yml/badge.svg`. In a private repository it is not visible from outside.

## Alerts

```markdown
> [!WARNING]
> This deletes the database. Make a backup first.
```

| Type | For |
|---|---|
| `NOTE` | Worth knowing even when skimming |
| `TIP` | A better or easier way |
| `IMPORTANT` | Needed to reach the goal |
| `WARNING` | Needs attention now, to avoid a problem |
| `CAUTION` | Risk or bad result of an action |

What turns it into a plain quote (*tested*): text after `[!WARNING]` on the same line, an unknown type such as `INFO`, or placing it in a list, a quote or `<details>`. Inside the alert, lists, code, links and several paragraphs work if each line starts with `>`.

## Collapsed sections

```markdown
<details>
<summary>Full log</summary>

Markdown **works** here because of the blank line above.

</details>
```

- `<details open>` starts expanded.
- `<summary>` is HTML: use `<b>` and `<code>` there, not `**` and backticks.
- Inside a list, indent the whole block to the text of the item.
- Good for logs, long output and rare cases. People do not open it, so nothing required goes there.

## Footnotes

```markdown
The limit is 500 KiB.[^limit]

[^limit]: Measured on the source file, not on the rendered page.
```

They are shown at the end of the page, wherever they are written. Names may contain words; the reader sees numbers. A reference without a definition is shown as is. Not supported in wikis.

## HTML

GitHub removes or shows as text anything that could run or restyle the page: `<script>`, `<style>`, `<iframe>`, forms, and the attributes `style`, `class` and `on...`. So colored text is not possible.

Useful: `<br>`, `<kbd>`, `<sub>`, `<sup>`, `<ins>`, `<mark>`, `<img>`, `<picture>`, `<details>`, `<table>` with `rowspan` and `colspan`, and `align` on `<p>`, `<div>` and `<img>`.

Markdown inside a block such as `<div align="center">` works only after a blank line (*tested*).

An HTML comment hides a note from the rendered page: `<!-- note -->`. It stays in the source, so nothing secret goes there. Comments suit hints in templates.

## Escaping

- A backslash before the character: `\*`, `\_`, `\#`, `\[`, `\|`, `\<`.
- Put names with `_`, `*`, `<` or `@` in backticks: `my_file_name`, `<T>`, `@types/node`. Without them `List<String>` loses its second part.
- `~one~` and `~~two~~` are both crossed out (*tested*). Write "about 5", not "~5", when a line has several of them.
- Bold next to letters may fail when it starts or ends with punctuation, such as quotes: `**«text»**word` stays as is (*tested*). Move the punctuation outside the asterisks.
- A `$` in a line with another `$` can start math: see `references/diagrams-and-math.md`.
