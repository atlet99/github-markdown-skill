# Rendering check 2

## pre

| a |
|---|
| <pre lang="js">let a = 1&#10;let b = 2</pre> |
| <pre>let a = 1<br>let b = 2</pre> |
| `let a = 1`<br>`let b = 2` |
| <pre><code>let a = 1<br>let b = <b>2</b></code></pre> |

## pre-html

<table><tr><td><pre lang="js">
let a = 1
let b = 2
</pre></td><td>x</td></tr></table>

## lt

```math
a<b
```

```math
a < b
```

```math
a<1, 1<b, b>a
```

```math
a \lt b, x<y
```

$a<b$ $`a<b`$ $`a<b>c`$ $`a<b, c>d`$ $a<b, c>d$

## latin

a$`x`$b, $`x`$b, a$`x`$ c, 2$`x`$3 *$`x`$* *$x$* _$x$_ ***$x$*** ~~$x$~~ $x$$y$ $`x`$$`y`$ $x$s $x$'s $x$…

## amp

```math
\begin{aligned}
a &= b & c &= d
\end{aligned}
```

$`\text{a \& b}`$ $`\text{a\_b}`$

## dd

text
$$
x^2
$$
more

$$x^2$$

$$
x^2 + \frac{1}{2}
$$

## color

$`{\color{red}x}`$ $`\color{red}{x}`$ $`\color{red}{x}y`$ $`\textcolor{#0969DA}{x}`$

## mm-w-class

```mermaid
flowchart LR
  a --> class
```

## mm-w-style

```mermaid
flowchart LR
  a --> style
```

## mm-w-click

```mermaid
flowchart LR
  a --> click
```

## mm-w-graph

```mermaid
flowchart LR
  a --> graph
```

## mm-w-subgraph

```mermaid
flowchart LR
  a --> subgraph
```

## mm-w-direction

```mermaid
flowchart LR
  a --> direction
```

## mm-w-default

```mermaid
flowchart LR
  a --> default
```

## mm-w-linkStyle

```mermaid
flowchart LR
  a --> linkStyle
```

## mm-w-classDef

```mermaid
flowchart LR
  a --> classDef
```

## mm-w-end

```mermaid
flowchart LR
  a --> end
```

## mm-w-End

```mermaid
flowchart LR
  a --> End
```

## mm-w-call

```mermaid
flowchart LR
  a --> call
```

## mm-w-href

```mermaid
flowchart LR
  a --> href
```

## mm-w-interpolate

```mermaid
flowchart LR
  a --> interpolate
```

## mm-w-top

```mermaid
flowchart LR
  a --> top
```

## mm-edge

```mermaid
flowchart LR
  a -->|"f(x)"| b -- text --> c -->|a [b]| d
```

## mm-curlyq

```mermaid
flowchart LR
  a{"f(x)?"} --> b("g[x]") --> c["x {y}"]
```

## mm-slash

```mermaid
flowchart LR
  a[/src/app] --> b[https://github.com]
```

## mm-xnode

```mermaid
flowchart LR
  a---xray --> b -->other
```

## mm-nl

```mermaid
flowchart LR
  a[one
  two] --> b[x\ny]
```

## mm-umlseq

```mermaid
sequenceDiagram
  A->>B: one; two
```

## mm-state-colon

```mermaid
stateDiagram-v2
  s1: Waiting: long (x)
  s1 --> s2: a: b
```

## mm-class-gen

```mermaid
classDiagram
  class Box~T~ {
    +get() T
    +Map~K, V~ items
  }
```

## mm-er-type

```mermaid
erDiagram
  A {
    varchar(20) name
    decimal price "in EUR"
  }
```

## mm-long

```mermaid
flowchart TD
  a[A label that is quite long and should wrap somewhere in the middle of the box] --> b
```
