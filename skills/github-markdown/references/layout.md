# Alignment, size and layout

GitHub's documentation describes alignment only for table columns. The rest works through HTML attributes that GitHub keeps, and CSS does not work at all. Everything here is *tested*: rendered with GitHub's API and measured on a file page of github.com in a wide and a narrow window on 2027-01-02.

Contents: [center, right, left](#center-right-left), [what does nothing](#what-does-nothing), [images](#images), [text around an image](#text-around-an-image), [tables](#tables), [columns](#columns), [diagrams, maps and formulas](#diagrams-maps-and-formulas), [spacing](#spacing), [HTML tags](#html-tags)

Use alignment for the header of a README and for images. Centered paragraphs and lists are hard to read.

## Center, right, left

| To align | Write |
|---|---|
| Anything written in Markdown | `<div align="center">`, a blank line, the Markdown, a blank line, `</div>` |
| A line of HTML: images, links, badges | `<p align="center">` … `</p>` without blank lines inside |
| A heading | `<h1 align="center">Name</h1>`. It gets an anchor and a place in the outline as usual |
| A table as a whole | A `<div align="center">` around it, or `<table align="center">` |
| A column of a table | `:---`, `:---:`, `---:` |
| One cell | `<td align="right" valign="top">` in an HTML table. In a Markdown table: `<div align="right">x</div>` in the cell |

`right` works in the same places, and `justify` on `<p>`.

```html
<div align="center">

<img src="docs/images/logo.svg" width="120" alt="Project name">

# Project name

One sentence about the project.

[Install](#install) · [Usage](#usage) · [Contributing](CONTRIBUTING.md)

</div>
```

- **A blank line inside `<p align="center">` ends the paragraph**, and everything after it is on the left. Without the blank line Markdown is not rendered there. So for Markdown take `<div>`.
- In a centered list the text moves, and the markers stay at the left edge. Keep lists outside.
- In a centered code block every line is centered by itself, which ruins the indents. Keep code outside.
- An alert inside any `<div>` becomes a plain quote.
- Without `</div>` the rest of the page is centered too.

## What does nothing

These are common advice from other sites. GitHub removes them or shows them as text:

- `<center>`, `style="text-align: center"`, `class`, `<font>`;
- `align` on `<span>`;
- `{: .center}`, `{width=80}`, `-> text <-`, `::: center`: they stay as text;
- `![alt](a.png =80x80)`: not even the image is shown;
- `[TOC]` and `[[_TOC_]]`. GitHub builds the outline itself.

## Images

- `width="400"` or `width="50%"`. An image never gets wider than the page.
- **Give only the width.** With `width` and `height` together the image is squeezed on a phone: the width shrinks and the height stays.
- Several images in a row: put them in one `<p align="center">`. In pixels they wrap on a phone, and with `width="49%"` two of them stay side by side.
- `align="center"` and `align="middle"` on `<img>` do not center it. They set its height against the line of text, which is useful for small icons. To center, align the `<p>` or `<div>` around.
- In `<picture>` the `align` goes on `<img>`, not on `<picture>`.
- There is no caption: GitHub removes `<figure>` and `<figcaption>`. Write the caption after `<br>` in the same `<p align="center">`, for example in `<sub>` or `<em>`.

## Text around an image

```html
<img src="docs/images/icon.png" align="right" width="120" alt="Icon of the project">

The text goes to the left of the image.

<br clear="both">

## The next section
```

`align="left"` and `align="right"` make the text flow around the image. GitHub adds a gap of 20 pixels, and `hspace` makes it larger. Without `<br clear="both">` the next heading also stands beside the image. On a phone a narrow strip is left for the text, so keep such an image under about 120 pixels. `<table align="right">` flows in the same way.

## Tables

- A Markdown table without colons: the header is centered, the cells are on the left. Set numbers to the right with `---:`.
- A table is as wide as its content. `width="100%"` on `<table>` and percentages on `<td>` do not stretch it. Set pixels on a cell: `<td width="400">`. Together about 860 fit on a wide screen. On a narrow one they shrink.
- To make a column of a Markdown table wider, put a wide word, `&nbsp;` between words, or an `<img>` of one pixel with `width="200" height="1" alt=""` in its header.
- Text that must not wrap: `<td nowrap>`, or `&nbsp;` between the words. Without it a narrow column breaks even `--long-options`.
- HTML tables keep `rowspan`, `colspan`, `align`, `valign`, `width`, `height` and `nowrap`. GitHub removes `border`, `bgcolor`, `<caption>` and `<col>`. There is always a border.
- A Markdown table cannot do without the header row. Its cells may be empty, and then a thin row is left.
- A cell of a Markdown table holds one line: no lists, headings or fences. `<br>`, `<ul><li>` and `<details>` in HTML work there.
- A cell of an HTML table holds any Markdown after a blank line: lists, code, diagrams, formulas, another table. An alert works there too, although GitHub advises against alerts inside other elements.
- A table works in a list (indent it to the text of the item), in a quote and in an alert.

## Columns

There are no columns. A table with one row does the job:

```html
<table>
<tr>
<td width="430" valign="top">

**Before**

![Old settings page](docs/images/before.png)

</td>
<td width="430" valign="top">

**After**

![New settings page](docs/images/after.png)

</td>
</tr>
</table>
```

On a phone the columns stay side by side and become narrow. Long text is easier to read one under the other.

## Diagrams, maps and formulas

- Mermaid diagrams and formulas in a `math` block are always in the center. Maps take the full width. `align` changes nothing.
- A formula on the left: write it in a line, `` $`…`$ ``, with `\displaystyle` for full size.
- A wide diagram is shrunk to the page until the text is unreadable. Turn it (`TD` instead of `LR`) or split it.
- Two diagrams side by side: a table as above, with a blank line around each fence. Each gets half the width.
- Positions inside a diagram: `references/diagrams-and-math.md`.

## Spacing

- Several spaces in a row become one. `&nbsp;` keeps them, `&emsp;` is wider and also indents a line.
- Extra vertical space: `<br>`, or a line with only `&nbsp;`.
- A word that may break: `&shy;`. GitHub removes `<wbr>`.
- Two lists in a row with the same marker become one. Put an empty HTML comment between them.
- Right-to-left text: `<div dir="rtl">` around it, or the text stays on the left.

## HTML tags

| Kept | Removed, only the text stays | Removed with the content |
|---|---|---|
| `<kbd>`, `<mark>`, `<ins>`, `<del>`, `<s>`, `<sub>`, `<sup>`, `<q>`, `<samp>`, `<var>`, `<ruby>`, `<dl>`, `<hr>`, `<details>`, `<picture>` | `<u>`, `<small>`, `<big>`, `<font>`, `<center>`, `<abbr>`, `<cite>`, `<time>`, `<figure>`, `<button>`, `<marquee>` | `<svg>`, `<video>` and `<audio>` with an outside address, `<progress>`, `<input>` |

- Underlined text: `<ins>`, because `<u>` is removed.
- Smaller text: `<sub>` or `<sup>`, because `<small>` is removed.
- A hint on hover: `title` on a link or a `<span>`.
- `<ol start="5">`, `type="a"` and `<li value="9">` work. In Markdown a list starts with the number of its first item.
- `<details name="faq">` with the same name on several blocks: opening one closes the others.
- A list of terms is `<dl><dt>Term</dt><dd>Meaning</dd></dl>`. `: Meaning` stays as text.
