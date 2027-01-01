# Diagrams, maps, models and math

All of these work in files, issues, pull requests, discussions and wikis. They are drawn in the browser on GitHub only: in an editor, a package registry or a terminal the reader sees the source. Put the main point in the text as well.

Sources: [diagrams](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams), [math](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions).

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

| To show | Use |
|---|---|
| Steps and decisions | `flowchart` |
| Messages between parts over time | `sequenceDiagram` |
| States and transitions | `stateDiagram-v2` |
| Tables and relations | `erDiagram` |
| Classes | `classDiagram` |
| Plan with dates | `gantt` |
| Branches | `gitGraph` |
| Shares of a whole | `pie` |

- **GitHub does not say when it updates Mermaid.** New diagram types and syntax may fail. To see the version, render a `mermaid` block that contains only the word `info`. Do not assume that a feature from the Mermaid site works; the types above have existed for years.
- Quote a label with special characters: `a["f(x): result"]`. Parentheses, brackets, colons and `#` break unquoted labels.
- A node named `end` in lowercase breaks a flowchart. Write `End` or use another name.
- Do not set colors unless they mean something: fixed ones are often unreadable in the other theme. If you set `fill`, set `color` too.
- Add `accTitle` and `accDescr` for screen readers.
- Keep it to about 10 to 15 nodes. Split a larger one. `LR` suits short chains; long ones fit better as `TD`, because pages are narrow.
- Links and scripts in nodes are restricted on GitHub. Put links in the text.

The checker does not parse Mermaid. Say so in the report, and ask the user to look at the preview.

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

## 3D models

An `stl` block with ASCII STL gives a model that can be rotated. Binary STL does not work in a block. For a real model commit the `.stl` file and link to it.

## Math

GitHub uses MathJax with LaTeX syntax.

| Form | Write |
|---|---|
| In a line | `$x^2$` |
| In a line, if it contains `_`, `*` or other Markdown characters | `` $`a_1 * b_1`$ `` |
| On its own | a `math` block |

````markdown
```math
\left( \sum_{k=1}^n a_k b_k \right)^2 \leq \left( \sum_{k=1}^n a_k^2 \right) \left( \sum_{k=1}^n b_k^2 \right)
```
````

- Prefer the `math` block to `$$`: Markdown does not touch its content, and it needs no line break before it.
- A dollar sign inside math is `\$`. Outside math, but in the same line, it is `<span>$</span>`.
- Two prices in one line, such as "$5 and $10", may turn into math. Use the `<span>` or write "5 USD".
- Macros differ from a full LaTeX installation: no packages, no `\usepackage`.
- For simple things use plain text: H<sub>2</sub>O is `H<sub>2</sub>O`.
