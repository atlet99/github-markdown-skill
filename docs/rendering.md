# Experiment

## mm-info

```mermaid
info
```

## mm-flowchart

```mermaid
---
title: Title
---
flowchart LR
  accTitle: T
  accDescr: D
  a["f(x): #quot;r#quot;"] --> b{Ok?}
  b -->|yes| c[(DB)] & d([Done])
  subgraph one [Group]
    c --> e
  end
  style a fill:#1f6feb,color:#fff
```

## mm-flowchart-markdown

```mermaid
flowchart LR
  a["`**bold** and
  _new line_`"] --> b["x<br>y"]
```

## mm-flowchart-math

```mermaid
flowchart LR
  a["$$x^2$$"] --> b["$$\\frac{1}{2}$$"]
```

## mm-flowchart-newshape

```mermaid
flowchart LR
  a@{ shape: cyl, label: "DB" } --> b@{ shape: doc, label: "Doc" }
  a e1@--> c
  e1@{ animate: true }
```

## mm-flowchart-icon

```mermaid
flowchart LR
  a[fa:fa-car Car] --> b
```

## mm-flowchart-click

```mermaid
flowchart LR
  a --> b
  click a "https://github.com/github/docs" "Docs"
```

## mm-flowchart-elk

```mermaid
---
config:
  layout: elk
---
flowchart LR
  a --> b
  a --> c
```

## mm-flowchart-look

```mermaid
---
config:
  look: handDrawn
  theme: neutral
---
flowchart LR
  a --> b
```

## mm-flowchart-end

```mermaid
flowchart LR
  a --> end
```

## mm-sequence

```mermaid
sequenceDiagram
  autonumber
  actor U as User
  participant S as Server
  U->>+S: Request
  Note over U,S: Note
  alt ok
    S-->>U: 200
  else error
    S--xU: 500
  end
  S-->>-U: Done
```

## mm-state

```mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Open: submit
  Open --> [*]
```

## mm-class

```mermaid
classDiagram
  class A {
    +int id
    +run() bool
  }
  A <|-- B
```

## mm-er

```mermaid
erDiagram
  USER ||--o{ ORDER : places
  USER {
    int id PK
    string name
  }
```

## mm-gantt

```mermaid
gantt
  dateFormat YYYY-MM-DD
  section A
  One :a1, 2027-01-01, 5d
  Two :after a1, 3d
```

## mm-pie

```mermaid
pie showData
  title Share
  "A" : 60
  "B" : 40
```

## mm-gitgraph

```mermaid
gitGraph
  commit
  branch dev
  commit
  checkout main
  merge dev tag: "v1"
```

## mm-mindmap

```mermaid
mindmap
  root((Skill))
    Code
    Math
```

## mm-timeline

```mermaid
timeline
  title History
  2025 : One
  2026 : Two
```

## mm-quadrant

```mermaid
quadrantChart
  x-axis Low --> High
  y-axis Low --> High
  A: [0.3, 0.6]
```

## mm-journey

```mermaid
journey
  title Day
  section Work
    Code: 5: Me
```

## mm-requirement

```mermaid
requirementDiagram
  requirement r {
    id: 1
    text: ok
    risk: low
    verifymethod: test
  }
```

## mm-c4

```mermaid
C4Context
  Person(a, "User")
  System(b, "System")
  Rel(a, b, "Uses")
```

## mm-sankey

```mermaid
sankey-beta
A,B,10
A,C,5
```

## mm-xychart

```mermaid
xychart-beta
  x-axis [jan, feb, mar]
  y-axis "N" 0 --> 10
  bar [3, 6, 9]
  line [2, 5, 8]
```

## mm-xychart-nobeta

```mermaid
xychart
  x-axis [jan, feb]
  bar [3, 6]
```

## mm-block

```mermaid
block-beta
  columns 2
  a b c d
```

## mm-packet

```mermaid
packet-beta
  0-15: "Source"
  16-31: "Dest"
```

## mm-architecture

```mermaid
architecture-beta
  service db(database)[DB]
  service web(server)[Web]
  web:R --> L:db
```

## mm-kanban

```mermaid
kanban
  Todo
    [Write]
  Done
    [Read]
```

## mm-radar

```mermaid
radar-beta
  axis a["A"], b["B"], c["C"]
  curve x["X"]{3, 4, 5}
```

## mm-treemap

```mermaid
treemap-beta
"Root"
  "A": 10
  "B": 20
```

## mm-zenuml

```mermaid
zenuml
  A->B: hi
```

## mm-venn

```mermaid
venn-beta
  set A
  set B
  union A,B
```

## mm-treeview

```mermaid
treeView-beta
  "src"
    "main.py"
```

[^1]: note $x$

## ma-inline

$x^2$

## ma-backtick

$`\{a\} \\ b`$

## ma-plain backslash

$\{a\}$

## ma-quoted

"$x$"

## ma-paren

($x$)

## ma-bracket

[$x$]

## ma-table



## ma-footnote

a[^1]

## ma-color

$`{\color{red}x}`$ $`\textcolor{blue}{y}`$

## ma-newcommand

$`\newcommand{\R}{\mathbb{R}} \R`$

## ma-newcommand later

$`\R`$

## ma-text

$`\text{если } x > 0`$

## ma-unicode

$`\unicode{x2713}`$

## ma-href

$`\href{https://github.com}{x}`$

## ma-operatorname

$`\operatorname{argmin}_x`$

## ma-ce

$`\ce{H2O}`$

## ma-require

$`\require{cancel}\cancel{x}`$

## ma-cancel

$`\cancel{x}`$

## ma-bbox

$`\bbox[yellow]{x}`$

## ma-boxed

$`\boxed{x}`$

## ma-style

$`\style{color:red}{x}`$

## ma-tag



## ma-link

[$`x`$](https://github.com)

## ma-div

<div>$x$</div>

## ma-bm

$`\boldsymbol{x}\;\mathbf{x}\;\bm{x}`$

## ma-price

$5, or 7$ now

## ma-lt

$a<b$ and $`a<b`$

## mb-aligned

```math
\begin{aligned}
a &= b + c \\
  &= d
\end{aligned}
```

## mb-align

```math
\begin{align}
a &= b \\
c &= d
\end{align}
```

## mb-cases

```math
f(x) = \begin{cases}
1 & x > 0 \\
0 & \text{otherwise}
\end{cases}
```

## mb-pmatrix

```math
\begin{pmatrix}
1 & 2 \\
3 & 4
\end{pmatrix}
```

## mb-tag

```math
x = 1 \tag{1}
```

## mb-label

```math
\begin{equation}
x = 1 \label{eq:a}
\end{equation}
```

## mb-cd

```math
\begin{CD}
A @>f>> B
\end{CD}
```

## mb-tikz

```math
\begin{tikzpicture}
\draw (0,0);
\end{tikzpicture}
```

## mb-blank

```math
x = 1

y = 2
```

## mb-dd

$$
\begin{pmatrix}
1 & 2 \\
3 & 4
\end{pmatrix}
$$

## mb-dd1

$$\begin{pmatrix}1 & 2 \\ 3 & 4\end{pmatrix}$$

## mb-table

| a | b |
| --- | --- |
| $`\vert x \vert`$ | $`\|x\|`$ |

## co-ansi

```ansi
[31mred[0m [1;32mgreen[0m
```

## co-swatch

`#0969DA`

## gj

```geojson
{"type":"FeatureCollection","features":[{"type":"Feature","properties":{"name":"Almaty","marker-color":"#d00"},"geometry":{"type":"Point","coordinates":[76.95,43.24]}}]}
```

## stl

```stl
solid t
facet normal 0 0 1
outer loop
vertex 0 0 0
vertex 1 0 0
vertex 0 1 0
endloop
endfacet
endsolid
```
