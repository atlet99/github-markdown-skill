# Rendering test, temporary

### m-plain

```mermaid
flowchart LR
  a[One] --> b[Two]
```

### m-center

<div align="center">

```mermaid
flowchart LR
  a[One] --> b[Two]
```

</div>

### m-right

<div align="right">

```mermaid
flowchart LR
  a[One] --> b[Two]
```

</div>

### m-td

<table><tr><td>

```mermaid
flowchart LR
  a[One] --> b[Two]
```

</td><td>

text

</td></tr></table>

### m-td-width

<table><tr><td width="430">

```mermaid
flowchart LR
  a[One] --> b[Two]
```

</td><td width="430">

```mermaid
flowchart LR
  a[One] --> b[Two]
```

</td></tr></table>

### m-list

- item

  ```mermaid
  flowchart LR
    a[One] --> b[Two]
  ```

### m-quote

> ```mermaid
> flowchart LR
>   a[One] --> b[Two]
> ```

### m-alert

> [!NOTE]
> ```mermaid
> flowchart LR
>   a[One] --> b[Two]
> ```

### m-details

<details open>
<summary>s</summary>

```mermaid
flowchart LR
  a[One] --> b[Two]
```

</details>

### m-details-closed

<details>
<summary>s</summary>

```mermaid
flowchart LR
  a[One] --> b[Two]
```

</details>

### geo-center

<div align="center">

```geojson
{"type":"Point","coordinates":[76.95,43.24]}
```

</div>

### geo-td

<table><tr><td width="430">

```geojson
{"type":"Point","coordinates":[76.95,43.24]}
```

</td></tr></table>

### m-tall

```mermaid
flowchart TD
  n0 --> n1
  n1 --> n2
  n2 --> n3
  n3 --> n4
  n4 --> n5
  n5 --> n6
  n6 --> n7
  n7 --> n8
  n8 --> n9
  n9 --> n10
  n10 --> n11
  n11 --> n12
  n12 --> n13
  n13 --> n14
```

### m-wide

```mermaid
flowchart LR
  n0[Step number 0] --> n1[Step number 1]
  n1[Step number 1] --> n2[Step number 2]
  n2[Step number 2] --> n3[Step number 3]
  n3[Step number 3] --> n4[Step number 4]
  n4[Step number 4] --> n5[Step number 5]
  n5[Step number 5] --> n6[Step number 6]
  n6[Step number 6] --> n7[Step number 7]
  n7[Step number 7] --> n8[Step number 8]
  n8[Step number 8] --> n9[Step number 9]
  n9[Step number 9] --> n10[Step number 10]
  n10[Step number 10] --> n11[Step number 11]
```

### m-rl

```mermaid
flowchart RL
  a[One] --> b[Two]
```

### m-bt

```mermaid
flowchart BT
  a[One] --> b[Two]
```

### m-subdir

```mermaid
flowchart LR
  subgraph one [Group]
    direction TB
    a --> b
  end
  subgraph two
    direction TB
    c --> d
  end
  one --> two
```

### m-subdir-lost

```mermaid
flowchart LR
  subgraph one [Group]
    direction TB
    a --> b
  end
  x --> a
  b --> y
```

### m-invisible

```mermaid
flowchart LR
  a ~~~ b
  a --> c
```

### m-longer

```mermaid
flowchart TD
  a --> b
  a ---> c
  a ----> d
```

### m-textleft

```mermaid
flowchart LR
  a["first long line<br>second"]
  style a text-align:left
```

### m-classdef-left

```mermaid
flowchart LR
  a["first long line<br>second"]:::l
  classDef l text-align:left
```

### m-html-left

```mermaid
flowchart LR
  a["<div style='text-align:left'>first long line<br>second</div>"]
```

### m-html-p

```mermaid
flowchart LR
  a["<p align=left>first long line<br>second</p>"]
```

### m-nbsp

```mermaid
flowchart LR
  a["x&nbsp;&nbsp;&nbsp;&nbsp;y"]
  b["#nbsp;#nbsp;z"]
```

### m-wrap

```mermaid
flowchart LR
  a["`this is a very long label that should wrap by itself somewhere in the middle of it because it is long`"]
```

### m-wrapwidth

```mermaid
---
config:
  flowchart:
    wrappingWidth: 500
---
flowchart LR
  a["`this is a very long label that should wrap by itself somewhere in the middle of it because it is long`"]
```

### m-curve

```mermaid
---
config:
  flowchart:
    curve: step
    nodeSpacing: 10
    rankSpacing: 150
---
flowchart LR
  a --> b
  a --> c
```

### m-init

```mermaid
%%{init: {'theme':'forest','flowchart':{'curve':'linear'}}}%%
flowchart LR
  a[One] --> b[Two]
```

### m-theme

```mermaid
---
config:
  theme: neutral
---
flowchart LR
  a[One] --> b[Two]
```

### m-base

```mermaid
---
config:
  theme: base
  themeVariables:
    primaryColor: '#ffcc00'
---
flowchart LR
  a[One] --> b[Two]
```

### m-themecss

```mermaid
---
config:
  themeCSS: '.node rect { fill: red; }'
---
flowchart LR
  a[One] --> b[Two]
```

### m-font

```mermaid
---
config:
  fontSize: 30
  fontFamily: monospace
---
flowchart LR
  a[One] --> b[Two]
```

### m-nomax

```mermaid
---
config:
  flowchart:
    useMaxWidth: false
---
flowchart LR
  a[One] --> b[Two]
```

### m-image

```mermaid
flowchart LR
  a@{ img: "https://github.githubassets.com/images/modules/logos_page/GitHub-Mark.png", label: "Logo", pos: "b", w: 60, h: 60, constraint: "on" }
  a --> b
```

### m-icon

```mermaid
flowchart LR
  a@{ icon: "logos:docker", label: "Docker" } --> b
```

### m-htmlimg

```mermaid
flowchart LR
  a["<img src='https://github.githubassets.com/images/modules/logos_page/GitHub-Mark.png' width='40'> x"]
```

### m-shapes

```mermaid
flowchart LR
  a@{ shape: docs, label: "docs" } --> b@{ shape: bolt, label: "x" } --> c@{ shape: brace, label: "comment" } --> d@{ shape: text, label: "text only" } --> e@{ shape: das } --> f@{ shape: lin-cyl, label: "disk" } --> g@{ shape: fork } --> h@{ shape: cloud, label: "cloud" }
```

### m-arrows

```mermaid
flowchart LR
  a <--> b o--o c x--x d -.-> e ==> f --- g -. text .-> h
```

### m-multi

```mermaid
flowchart LR
  a & b --> c & d
```

### m-linkstyle

```mermaid
flowchart LR
  a --> b --> c
  linkStyle 1 stroke:red,stroke-width:4px
```

### m-sub-style

```mermaid
flowchart LR
  subgraph s [" "]
    a --> b
  end
  style s fill:none,stroke-dasharray:5 5
```

### s-plain

```mermaid
sequenceDiagram
  participant A
  participant B
  A->>B: a fairly long message here<br>two
  Note over A,B: note
```

### s-nomirror

```mermaid
---
config:
  sequence:
    mirrorActors: false
---
sequenceDiagram
  participant A
  participant B
  A->>B: a fairly long message here<br>two
  Note over A,B: note
```

### s-align

```mermaid
---
config:
  sequence:
    messageAlign: left
    noteAlign: left
---
sequenceDiagram
  participant A
  participant B
  A->>B: a fairly long message here<br>two
  Note over A,B: note
```

### s-right

```mermaid
---
config:
  sequence:
    rightAngles: true
---
sequenceDiagram
  A->>A: self
  A->>B: x
```

### s-box

```mermaid
sequenceDiagram
  box Aqua Group
    participant A
    participant B
  end
  participant C
  A->>+B: x
  B-->>-A: y
  rect rgba(0,128,255,0.2)
    B->>C: z
  end
  loop every minute
    A-)C: async
  end
  par one
    A->>B: 1
  and two
    A->>C: 2
  end
  critical c
    A->>B: q
  option o
    A->>B: w
  end
  break stop
    A-xB: lost
  end
```

### s-create

```mermaid
sequenceDiagram
  A->>B: x
  create participant C
  B->>C: new
  destroy C
  C-->>B: bye
```

### s-types

```mermaid
sequenceDiagram
  participant A@{ "type": "database" }
  participant Q@{ "type": "queue" }
  actor U
  U->>A: x
  A<<->>Q: both
```

### s-wrap

```mermaid
sequenceDiagram
  A->>B:wrap: this is a very long message which ought to be wrapped somewhere in the middle because of its length
  Note right of B: side note
  Note left of A: left note
```

### c-dir

```mermaid
classDiagram
  direction LR
  class A~T~ {
    +int id
    -run()* void
  }
  namespace N {
    class B
  }
  A "1" --> "*" B : has
  note for A "hello"
```

### st-dir

```mermaid
stateDiagram-v2
  direction LR
  [*] --> A
  state A {
    [*] --> x
    --
    [*] --> y
  }
  A --> [*]
  note right of A : hi
```

### er-dir

```mermaid
erDiagram
  direction LR
  U ||--o{ O : places
  U {
    int id PK "comment"
  }
```

### git-tb

```mermaid
gitGraph TB:
  commit id: "a" tag: "v1"
  branch dev
  commit type: HIGHLIGHT
  checkout main
  merge dev
```

### gantt-opts

```mermaid
---
displayMode: compact
---
gantt
  title T
  dateFormat YYYY-MM-DD
  axisFormat %d.%m
  tickInterval 1week
  excludes weekends
  todayMarker off
  section S
  One :done, crit, a, 2027-01-04, 5d
  Two :active, after a, 3d
  End :milestone, 2027-01-20, 0d
  Mark :vert, v, 2027-01-10, 0d
```

### xy-h

```mermaid
xychart horizontal
  title "T"
  x-axis [a, b, c]
  y-axis "n" 0 --> 10
  bar [3, 7, 9]
```

### xy-size

```mermaid
---
config:
  xyChart:
    width: 400
    height: 200
    showDataLabel: true
---
xychart
  x-axis [a, b, c]
  bar [3, 7, 9]
  line [2, 5, 8]
```

### pie-opts

```mermaid
---
config:
  pie:
    textPosition: 0.4
    legendPosition: bottom
---
pie showData
  title T
  "a" : 3
  "b" : 5
```

### tl-td

```mermaid
timeline TD
  title T
  2026 : a : b
  2027 : c
```

### mind-tidy

```mermaid
---
config:
  layout: tidy-tree
---
mindmap
  root((R))
    a
      a1
    b
    c
```

### block-cols

```mermaid
block
  columns 3
  a["A"]:2 b
  space c d
  e:3
  a --> c
```

### m-tree

```mermaid
treeView-beta
  "src"
    "main.py"
  "README.md"
```

### m-swimlane

```mermaid
swimlane-beta
  a --> b
```

### m-event

```mermaid
eventmodeling
  tf 01 ui X
```

### m-wardley

```mermaid
wardley-beta
  title T
  component A [0.5, 0.5]
```

### m-cynefin

```mermaid
cynefin-beta
  title T
```

### x-center-default

```math
a = b
```

### x-div-left

<div align="left">

```math
a = b
```

</div>

### x-div-right

<div align="right">

```math
a = b
```

</div>

### x-inline-display

$`\displaystyle \sum_{i=1}^n i`$ and $`\sum_{i=1}^n i`$

### x-flalign

```math
\begin{flalign}
a &= b &&\\
c &= d
\end{flalign}
```

### x-aligned

```math
\begin{aligned}
x + 1 &= 2 && \text{given} \\
x &= 1 && \text{subtract}
\end{aligned}
```

### x-array

```math
\begin{array}{l|c:r}
a & bbbb & c \\[10pt]
\hline
aaaa & b & cccc
\end{array}
```

### x-tag

```math
a = b \tag{1}
```

### x-alignat

```math
\begin{alignat}{2}
a &= b &\quad c &= d
\end{alignat}
```

### x-multline

```math
\begin{multline}
a + b + c \\
+ d
\end{multline}
```

### x-split

```math
\begin{split}
a &= b \\
&= c
\end{split}
```

### x-gathered

```math
\left.\begin{gathered}
a \\ bbb
\end{gathered}\right\}
```

### x-space

$`a\,b\;c\quad d\qquad e\hspace{2em}f\!g\kern3pt h~i`$

### x-size

$`\tiny a \small b \large c \Large d \Huge e`$

### x-lap

$`\llap{a}b\rlap{/}c\smash{d}\raise 5pt {e}\lower 5pt {f}`$

### x-stack

$`\overset{a}{b}\underset{c}{d}\stackrel{e}{f}\substack{g\\h}\overbrace{x}^{n}\binom{n}{k}`$

### x-hfill

```math
a \hfill b
```

### x-newline

```math
a \\ b
```

### x-displaylines

```math
\displaylines{a \\ bbb}
```

### x-two

```math
a = b

c = d
```

### x-rule

$`\rule{2em}{1pt}\vphantom{x}\hphantom{x}\mathstrut`$

### x-limits

$`\sum\limits_{i}^{n}\ \lim_{x\to0}\ \sum\nolimits_i`$

### x-bsmall

$`\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\begin{bmatrix}1&2\end{bmatrix}\begin{vmatrix}1\end{vmatrix}`$

### x-not

$`\not= \neq \iff \implies \because \therefore \mathop{x}\limits^a`$

### x-td

<table><tr><td>

```math
a = b
```

</td><td>

$`c`$

</td></tr></table>

### x-list

- item

  ```math
  a = b
  ```

### x-alert

> [!NOTE]
> ```math
> a = b
> ```

### x-details

<details open>
<summary>s</summary>

```math
a = b
```

</details>

### x-heading

#### Energy $`E`$

### x-long

```math
x_{0} + x_{1} + x_{2} + x_{3} + x_{4} + x_{5} + x_{6} + x_{7} + x_{8} + x_{9} + x_{10} + x_{11} + x_{12} + x_{13} + x_{14} + x_{15} + x_{16} + x_{17} + x_{18} + x_{19} + x_{20} + x_{21} + x_{22} + x_{23} + x_{24} + x_{25} + x_{26} + x_{27} + x_{28} + x_{29} + x_{30} + x_{31} + x_{32} + x_{33} + x_{34} + x_{35} + x_{36} + x_{37} + x_{38} + x_{39} + x_{40} + x_{41} + x_{42} + x_{43} + x_{44} + x_{45} + x_{46} + x_{47} + x_{48} + x_{49} + x_{50} + x_{51} + x_{52} + x_{53} + x_{54} + x_{55} + x_{56} + x_{57} + x_{58} + x_{59} + x_{60} + x_{61} + x_{62} + x_{63} + x_{64} + x_{65} + x_{66} + x_{67} + x_{68} + x_{69}
```

### x-cellalign

| l | r |
| :-- | --: |
| $`a`$ | $`bbbb`$ |
| text text | $`b`$ |

### h-wh

<img src="../.claude-plugin/icon.png" width="800" height="300" alt="x">

### h-hidden

<img src="../.claude-plugin/icon.png" width="80" alt="x" align="left">

Some text beside the image.

<br clear="both">

#### Under the image

x

### h-accordion

<details name="faq" open>
<summary>one</summary>

x

</details>

<details name="faq">
<summary>two</summary>

y

</details>

### h-alert-td

<table><tr><td width="400">

> [!NOTE]
> left

</td><td width="400">

> [!WARNING]
> right

</td></tr></table>

### h-row

<p align="center">
  <img src="../.claude-plugin/icon.png" width="200" alt="x">
  <img src="../.claude-plugin/icon.png" width="200" alt="x">
  <img src="../.claude-plugin/icon.png" width="200" alt="x">
</p>

### h-pcts

<p>
  <img src="../.claude-plugin/icon.png" width="49%" alt="x">
  <img src="../.claude-plugin/icon.png" width="49%" alt="x">
</p>

### h-mdtable-img

| Before | After |
| :---: | :---: |
| <img src="../.claude-plugin/icon.png" width="300" alt="x"> | <img src="../.claude-plugin/icon.png" width="300" alt="x"> |

### h-codecenter

<div align="center">

```text
a
longer line
```

</div>

### h-nowrap

<table><tr><th nowrap>--long-option-name here</th><td>many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words </td></tr></table>

### h-wraptable

| Option here with words | Text |
| --- | --- |
| `--a-very-long-option-name=value` | many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words many words  |


### h-picture

<picture align="right"><source media="(prefers-color-scheme: dark)" srcset="../.claude-plugin/icon.png"><img src="../.claude-plugin/icon.png" width="80" alt="x" align="right"></picture>

text
