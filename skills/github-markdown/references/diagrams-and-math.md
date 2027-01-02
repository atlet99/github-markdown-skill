# Diagrams, maps, models and math

All of these work in files, issues, pull requests, discussions and wikis. They are drawn in the browser on GitHub only: in an editor, a package registry or a terminal the reader sees the source. Put the main point in the text as well.

Sources: [diagrams](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams), [math](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions). *Tested* means seen on a file page of github.com on 2027-01-02, formulas in Chrome 159, Firefox 162 and WebKit 27.2, the engine of Safari. GitHub's documentation lists neither the supported diagram types nor the math commands.

Contents: [Mermaid](#mermaid), [maps](#maps), [3D models](#3d-models), [math](#math)

## Mermaid

````markdown
```mermaid
flowchart LR
    accTitle: Release process
    accDescr: A merge starts the checks. If they pass, the package is signed and published.
    merge[Merge] --> checks{Checks pass?}
    checks -->|yes| sign[Sign] --> publish[Publish]
    checks -->|no| fix[Fix in a new pull request]
```
````

GitHub ran Mermaid 12.4.1 on 2027-01-02 and does not announce updates. To see the current version, render a `mermaid` block that contains only the word `info`.

### Types

All of these are drawn (*tested*):

| To show | Use |
|---|---|
| Steps and decisions | `flowchart` |
| Messages between parts over time | `sequenceDiagram` |
| States and transitions | `stateDiagram-v2` |
| Tables and relations | `erDiagram` |
| Classes | `classDiagram` |
| Services and how they are connected | `architecture-beta`, `C4Context` |
| Plan with dates | `gantt` |
| Events by period | `timeline` |
| Tasks by column | `kanban` |
| Branches | `gitGraph` |
| Ideas around a topic | `mindmap` |
| Causes of a problem | `ishikawa-beta` |
| Files and folders | `treeView-beta` |
| Shares of a whole | `pie showData` |
| Bars and lines | `xychart` |
| Amounts that flow and split | `sankey` |
| Sizes within a hierarchy | `treemap-beta` |
| Two scales, four areas | `quadrantChart` |
| Profiles on several axes | `radar-beta` |
| Overlapping groups | `venn-beta` |
| Bits of a protocol header | `packet` |
| Requirements, steps of a user, a plain grid | `requirementDiagram`, `journey`, `block` |

`zenuml` is not supported: it gives an error (*tested*). Names with `-beta` may change, so use those types only when a plain one does not do, and tell the user.

### What breaks a flowchart

The reader gets an error box instead of the diagram (*tested*):

- `a[f(x)]`, `a{f(x)}`, `a[x {y}]`, `a[say "hi"]`, `a -->|f(x)| b`: brackets of any kind and quotes in a label, also on an arrow. Write `a["f(x)"]` and `-->|"f(x)"|`, and `#quot;` for a quote inside.
- `a[/src/app]`: a slash at the start means another shape. Write `a["/src/app"]`. Colons, `#` and letters of any alphabet are fine without quotes.
- A node named with a keyword in this exact case: `end`, `class`, `style`, `click`, `graph`, `subgraph`, `classDef`, `linkStyle`, `call`, `href`, `interpolate`. Write `End` or `styleNode`. In a label these words are fine.
- `a---oops`: an `o` or `x` right after the line becomes the end of the arrow, and the node is called `ops`. There is no error. Put a space.

In a sequence diagram `;` in a message gives an error, and `#1` disappears from it. Write `#59;` and `#35;1`.

### Little-known, and works

- Markdown in a label: ``a["`**bold** and _italic_`"]``. `<br>` breaks a line.
- Shapes by name: `a@{ shape: cyl, label: "Database" }`, also `doc`. Animated arrow: `a e1@--> b`, then `e1@{ animate: true }`.
- A large graph with crossing lines: another layout engine, set in the block itself:

  ````markdown
  ```mermaid
  ---
  title: Services
  config:
    layout: elk
    look: handDrawn
  ---
  flowchart LR
      web --> api --> db[(Database)]
  ```
  ````

- Links: `click api "https://github.com/OWNER/REPO" "Tooltip"`. Repeat an important link in the text.
- `autonumber`, `alt`/`else`, `Note over A,B: text` and `actor` in sequence diagrams; `%%` starts a comment.

Does not work: math in labels (`$$x^2$$` leaves the label empty) and Font Awesome icons (`fa:fa-car` disappears). Both give no error (*tested*).

### Positions inside a diagram

All *tested*. The diagram itself is always in the center of the page.

- Labels are centered. Text on the left: `style a text-align:left`, or `classDef left text-align:left` and `a:::left` for several nodes.
- A label wraps by itself at about 200 pixels if it is written as Markdown: ``a["`long text`"]``. Another width: `wrappingWidth: 500` under `config: flowchart:`. `<br>` breaks a line where you want.
- `subgraph` may have its own `direction TB`, **but only while arrows go to the subgraph as a whole**. One arrow from outside to a node inside, and the direction is ignored without an error.
- `a ~~~ b` is an invisible link: it puts `b` after `a`.
- Sequence diagrams: `messageAlign: left`, `noteAlign: left`, and `mirrorActors: false` to leave out the second row of names, all under `config: sequence:`. `box Group … end` frames participants.
- An exact grid: `block` with `columns 3`, `a:2` for a wide cell and `space` for an empty one.
- `xychart horizontal`, `timeline TD` and `gitGraph TB:` turn the diagram. `classDiagram`, `stateDiagram-v2` and `erDiagram` take `direction LR`.
- `legendPosition: bottom` under `config: pie:` puts the legend under the circle.

Ignored without an error: longer arrows (`---->`), `curve`, `nodeSpacing`, `rankSpacing`, `fontSize`, `layout: tidy-tree`. A picture in a label (`<img>`) leaves an empty place, `a@{ img: "…" }` breaks the whole diagram, and `a@{ icon: "…" }` shows a question mark.

### Quality

- Do not set colors unless they mean something: fixed ones are often unreadable in the other theme. If you set `fill`, set `color` too.
- Add `accTitle` and `accDescr` for screen readers.
- GitHub puts its zoom buttons over the lower right corner, and they can cover a node there.
- Keep it to about 10 to 15 nodes. Split a larger one. `LR` suits short chains; long ones fit better as `TD`, because pages are narrow.
- The checker finds only some of the traps above. Say so in the report, and ask the user to look at the preview.

## Maps

A `geojson` or `topojson` block with valid JSON gives an interactive map. Coordinates are longitude first, then latitude:

````markdown
```geojson
{
  "type": "Feature",
  "properties": { "name": "Almaty" },
  "geometry": { "type": "Point", "coordinates": [76.95, 43.24] }
}
```
````

Committed `.geojson` and `.topojson` files are shown as maps too.

## 3D models

An `stl` block with ASCII STL gives a model that can be rotated. Binary STL does not work in a block. For a real model commit the `.stl` file, up to 10 MB, and link to it.

Tables of data: a committed `.csv` or `.tsv` up to 512 KB is shown as a table with search. Link to it instead of pasting a hundred rows. Source: [non-code files](https://docs.github.com/en/repositories/working-with-files/using-files/working-with-non-code-files).

## Math

GitHub uses MathJax with LaTeX syntax. Markdown reads the line first, and that is where most formulas break.

| Form | Write |
|---|---|
| In a line, letters, digits, `^`, `_` and commands only | `$x^2$`, `$\frac{1}{2}$` |
| In a line, everything else | `` $`\{a_1, b_1\}`$ `` |
| On its own | a `math` block |

````markdown
```math
f(x) = \begin{cases}
1 & x > 0 \cr
0 & \text{otherwise}
\end{cases}
```
````

### What Markdown breaks

All *tested*, and none gives an error:

- **A backslash before punctuation is removed** in `$...$` and `$$`: `\{a\}` loses its braces, `\,` turns into a comma, `\%` and `\#` stop working, and `\\` no longer starts a new line, so a matrix in a one-line `$$` becomes one row. Use `` $`...`$ `` or a `math` block: backslashes stay there.
- **In a `math` block `<` right before a letter swallows what follows:** `a<b` shows only `a`. Write `a < b` or `a \lt b`. In a line it is safe.
- **In a `math` block `\\` at the end of a line becomes `\\\`.** The next row starts with an extra space, and before `\hline` or in `CD` the formula turns into the error "Misplaced \hline" or its arrows move. End rows with `\cr`, or go on in the same line after `\\`.
- `$$` needs an empty line before it, or it stays plain text. In `$$` over several lines, an empty line or a line starting with `+`, `-` or `*` ends the formula. In a list `$$` stays plain text. A `math` block works in both cases.
- The opening `$` needs a space or an opening parenthesis before it, the closing one no letter or digit after it, and there are no spaces inside. `"$x$"`, `[$x$]` and `2$x$` stay plain text. With backticks the quotes and brackets work, but a Latin letter right before does not.
- Math does not work in link text, in italics (`*$x$*`) and right inside an HTML block such as `<div>$x$</div>`. A blank line before it helps.
- In a table, `|x|` splits the cell. Write `` $`\lvert x \rvert`$ ``.

### Dollars that are not math

`$5 and $10`, `$HOME and $PATH` stay text. Trouble starts when a later `$` stands right after a character and before a space: `from $5, up to 10$` becomes a formula (*tested*). Write `<span>$</span>5`, or "5 USD". Names of variables go into backticks. A dollar inside a formula is `` $`\$5`$ ``.

### What depends on the browser

GitHub sends formulas as MathML, and the browser draws them. Most readers use Chrome, which draws less than Firefox, and nobody gets an error (*tested*):

| Formula | Chrome | Safari | Firefox | Safe way |
|---|---|---|---|---|
| `\mathbb{R}`, `\mathcal{O}`, `\mathfrak{g}`, `\mathbf{v}`, `\boldsymbol{x}` | Plain letter: ℝ looks like R | Works | Works | Type the character itself: `ℝ`, `𝒪`, `𝔤`, `𝐯`, `𝒙` |
| `\tag{1}` | Number and formula are squeezed into a column | Number on the left | Lost in `align` | `\qquad \text{(1)}` |
| `\cancel{x}`, `\boxed{x}`, `\enclose{…}{x}` | Nothing is drawn around or over `x` | Works, `\cancel` is hard to see | Works | Say it in words |
| `\hline` and `\|` in `array` | No lines | No vertical lines | Works | A Markdown table, or for a matrix `\middle\|` |
| Columns of `aligned`, `align`, `array` | Not aligned to the right or left | Works, with a gap before `=` | Works | Start each row with `&` if all begin on the left |
| `\ce{H2O}` | Works | The digits are lost | Works | `H<sub>2</sub>O` in the text |
| A long formula | Scrolls | Scrolls | Wraps | Break it into rows yourself |

The matrix with a line between its parts:

````markdown
```math
\left[ \begin{matrix} 1 & 2 \\ 4 & 5 \end{matrix} \;\middle|\; \begin{matrix} 3 \\ 6 \end{matrix} \right]
```
````

`flalign` and `multline` look different in each browser, and `\hfill` gives an error. `\quad`, `\hspace{2em}`, `\,`, `\displaystyle`, `\large`, `\overset`, `\underset`, `\substack`, `\binom`, `\left(` and `\right)` work everywhere.

### Commands

| Works (*tested*) | |
|---|---|
| Several lines | `aligned`, `align`, `gather`, `cases`, `array`, `pmatrix`, `bmatrix` |
| Numbers | `\qquad \text{(1)}`. `\eqref` shows `(???)`: refer to the number in words |
| Chemistry and units | `\ce{2H2 + O2 -> 2H2O}`, `\pu{5 kg}` |
| Color | `{\color{red}x}`, `\textcolor{blue}{x}`. This is the only colored text on GitHub; do not use it for prose |
| Marks | `\underbrace{a+b}_{n}`, `\overline{AB}`, `\vec{v}`, `\hat{x}`, `\xrightarrow{k}` |
| Letters | `ℝ`, `𝒪` and other characters typed directly, `\text{…}` in any alphabet |
| Commutative diagrams | `CD` environment, with `\cr` at the end of rows |

| Does not work (*tested*) | Instead |
|---|---|
| `\operatorname{argmin}` | `\mathop{\mathrm{argmin}}` |
| `\newcommand`, `\def` | Write the command out |
| `\bm` | The bold character itself: `𝒙` |
| `\SI` | `\pu` |
| `\dv` | `\frac{dx}{dy}` |
| `\href` | A link in the text |
| `\unicode` | The character itself, in `\text{}` |
| `\colorbox`, `\fcolorbox`, `\bbox`, `\phantom`, `\style`, `\require`, `\includegraphics`, `tikzpicture` | Nothing; draw with Mermaid or add an image |

`\operatorname`, `\unicode`, `\colorbox`, `\fcolorbox`, `\phantom` and `tikzpicture` replace the formula with an error message. The others show the command in red. The checker finds all but `tikzpicture`.

For simple things use plain text: H<sub>2</sub>O is `H<sub>2</sub>O`.
