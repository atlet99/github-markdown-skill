# Experiment 2

## nn-paren

```mermaid
flowchart LR
  a[f(x)] --> b
```

## nn-colon

```mermaid
flowchart LR
  a[x: y] --> b
```

## nn-hash

```mermaid
flowchart LR
  a[issue #1] --> b
```

## nn-endlabel

```mermaid
flowchart LR
  a[the end] --> b
```

## nn-brackets

```mermaid
flowchart LR
  a[x[0]] --> b
```

## nn-quotes

```mermaid
flowchart LR
  a[say "hi"] --> b
```

## nn-onode

```mermaid
flowchart LR
  a---oops --> b
```

## nn-comment

```mermaid
flowchart LR
  %% note
  a --> b
```

## nn-semicolon

```mermaid
sequenceDiagram
  A->>B: one; two
```

## nn-seqhash

```mermaid
sequenceDiagram
  A->>B: issue #1
```

## nn-seqend

```mermaid
sequenceDiagram
  A->>B: end
```

## nn-init

```mermaid
%%{init: {'theme':'forest'}}%%
flowchart LR
  a --> b
```

## nn-classdef

```mermaid
flowchart LR
  a:::hot --> b
  classDef hot fill:#b00,color:#fff
```

## nn-nobeta-sankey

```mermaid
sankey
A,B,10
```

## nn-nobeta-packet

```mermaid
packet
  0-15: "S"
```

## nn-nobeta-block

```mermaid
block
  columns 2
  a b
```

## nn-ishikawa

```mermaid
ishikawa-beta
  Problem
    Cause
```

## nn-wardley

```mermaid
wardley-beta
  title T
  component A [0.5, 0.5]
```

## nn-list

```mermaid
flowchart LR
  a["1. First"] --> b["- item"]
```

## nn-cyr

```mermaid
flowchart LR
  Узел[Начало] --> Конец[Готово]
```

## nn-svgid

```mermaid
flowchart TD
  a --> b
```

## tt-mathop

```math
\mathop{\mathrm{argmin}}_x f
```

## tt-mathrm

```math
\mathrm{argmin}\,x
```

## tt-underbrace

```math
\underbrace{a+b}_{n}
```

## tt-xrightarrow

```math
\xrightarrow{k}
```

## tt-ce2

```math
\ce{2H2 + O2 -> 2H2O}
```

## tt-def

```math
\def\R{x}\R
```

## tt-dv

```math
\dv{x}{y}
```

## tt-pu

```math
\pu{5 kg}
```

## tt-SI

```math
\SI{5}{kg}
```

## tt-colorbox

```math
\colorbox{yellow}{x}
```

## tt-fcolorbox

```math
\fcolorbox{red}{white}{x}
```

## tt-mathscr

```math
\mathscr{L}\,\mathfrak{g}\,\mathbb{R}\,\mathcal{O}
```

## tt-array

```math
\begin{array}{c|c}
a & b \\ \hline
c & d
\end{array}
```

## tt-gather

```math
\begin{gather}
a \\
b
\end{gather}
```

## tt-eqref

```math
x \label{z} \tag{1}
\eqref{z}
```

## tt-lim

```math
\lim_{x\to 0}\sup_n \Pr\gcd
```

## tt-small

```math
{\small x}\,{\large x}
```

## tt-phantom

```math
\phantom{x}y
```

## tt-mathchoice

```math
\enclose{circle}{x}
```

## tt-verb

```math
\verb|x|
```

## tt-cssId

```math
\cssId{a}{x}
```

## tt-includegraphics

```math
\includegraphics{x}
```

## tt-substack

```math
\sum_{\substack{i<n\\ j<m}} a
```

## tt-bold

```math
\pmb{x}\,\boldsymbol{x}
```

## tt-align tag

```math
\begin{align}
a &= b \tag{A} \\
c &= d \notag
\end{align}
```

## tt-degree

```math
90^\circ, 5\,\mathrm{m/s^2}
```

## tt-char

```math
\char65
```

