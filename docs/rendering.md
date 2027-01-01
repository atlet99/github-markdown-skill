# Rendering check

## ex1 syntax 46

| Option | Default | Meaning |
| :--- | ---: | :---: |
| `a \| b` | 10 | Left, right and centered columns |

## ex2 syntax 80

<img src="docs/images/screen.png" width="600" alt="Settings page with the token field highlighted">

## ex3 syntax 86

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/logo-dark.svg">
  <img src="docs/images/logo-light.svg" width="400" alt="Project name">
</picture>

## ex4 syntax 100

> [!WARNING]
> This deletes the database. Make a backup first.

## ex5 syntax 117

<details>
<summary>Full log</summary>

Markdown **works** here because of the blank line above.

</details>

## ex6 syntax 133

The limit is 500 KiB.[^limit]

[^limit]: Measured on the source file, not on the rendered page.

## ex7 code 36

````markdown
```bash
make test
```
````

## ex8 code 66

```diff
@@ settings.py @@
- timeout = 10
+ timeout = 30
! changed line
# comment
```

## ex9 code 86

<pre><code>name: <b>my-tool</b>
uses: <a href="docs/actions.md">owner/action</a>
<del>old: 1</del>
<ins>new: 2</ins>
</code></pre>

## ex10 code 104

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

## ex11 diagrams-and-math 11

```mermaid
flowchart LR
    accTitle: Release process
    accDescr: A merge starts the checks. If they pass, the package is signed and published.
    merge[Merge] --> checks{Checks pass?}
    checks -->|yes| sign[Sign] --> publish[Publish]
    checks -->|no| fix[Fix in a new pull request]
```

## ex12 diagrams-and-math 71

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

## ex13 diagrams-and-math 100

```geojson
{
  "type": "Feature",
  "properties": { "name": "Almaty" },
  "geometry": { "type": "Point", "coordinates": [76.95, 43.24] }
}
```

## ex14 diagrams-and-math 128

```math
f(x) = \begin{cases}
1 & x > 0 \\
0 & \text{otherwise}
\end{cases}
```

## mm-seq-entities

```mermaid
sequenceDiagram
  actor U as User
  A->>B: one#59; two #35;1
  Note over A,B: text
```

## mm-click

```mermaid
flowchart LR
  web --> api
  click api "https://github.com/github/docs" "Tooltip"
```

## mm-quot

```mermaid
flowchart LR
  a["say #quot;hi#quot;"] --> b["`**bold** and _italic_`"]
  b --> c["x<br>y"]
```

## mm-fill

```mermaid
flowchart LR
  a --> b
  style a fill:#1f6feb,color:#fff
```

## mm-curly

```mermaid
flowchart LR
  a{f(x)} --> b(g[x]) --> c[x / y, z; w]
```

## mm-curly2

```mermaid
flowchart LR
  a[x {y}] --> b
```

## mm-pipe

```mermaid
flowchart LR
  a -->|f(x)| b
```

## mm-at

```mermaid
flowchart LR
  a[user@host] --> b[50%] --> c[a & b] --> d[x < y]
```

## mm-default

```mermaid
flowchart LR
  default --> b
```

## mm-class

```mermaid
flowchart LR
  class --> style
```

## mm-state-end

```mermaid
stateDiagram-v2
  state end
  [*] --> end
```

## mm-seq-paren

```mermaid
sequenceDiagram
  participant A as API (v2)
  A->>A: f(x) [y] "z"
```

## mm-er-space

```mermaid
erDiagram
  "ORDER ITEM" ||--|| B : "has one"
```

## mm-gantt-colon

```mermaid
gantt
  title A: b
  dateFormat YYYY-MM-DD
  One: two :a, 2027-01-01, 2d
```

## mm-pie

```mermaid
pie showData
  "A" : 1
  "B" : 2
```

## in-list

1. a

   ```mermaid
   flowchart LR
     x --> y
   ```

2. b

## in-details

<details>
<summary>S</summary>

```mermaid
flowchart LR
  x --> y
```

</details>

## in-quote

> ```mermaid
> flowchart LR
>   x --> y
> ```

## in-alert

> [!NOTE]
> ```mermaid
> flowchart LR
>   x --> y
> ```
>
> $`x^2`$

## topojson

```topojson
{"type":"Topology","objects":{"p":{"type":"Point","coordinates":[76.95,43.24]}},"arcs":[]}
```

## mi-0

a $`\begin{aligned}a&=b\\c&=d\end{aligned}`$ b

## mi-1

a $`\mathop{\mathrm{argmin}}_x f`$ b

## mi-2

a $`\textcolor{blue}{x}`$ b

## mi-3

a $`{\color{red}x}`$ b

## mi-4

a $`\cancel{x}\;\boxed{x}\;\enclose{circle}{x}`$ b

## mi-5

a $`\underbrace{a+b}_{n}\xrightarrow{k}`$ b

## mi-6

a $`\text{✓}\;\text{если}`$ b

## mi-7

a $`\frac{dx}{dy}`$ b

## mi-8

a $`\lvert x \rvert`$ b

## mi-9

a $`\$5`$ b

## mi-10

a $`a<b`$ b

## mi-11

a $`a \lt b`$ b

## mi-12

a $`\sum_{\substack{i \lt n \\ j \lt m}} a`$ b

## mi-13

a $`\sum_{\substack{i < n \\ j < m}} a`$ b

## mi-14

a $`\ce{2H2 + O2 -> 2H2O}`$ b

## mi-15

a $`\pu{5 kg}`$ b

## mi-16

a $`\begin{pmatrix}1&2\\3&4\end{pmatrix}`$ b

## mi-17

a $`50\%\,\#1`$ b

## mi-18

a $`x \tag{1}`$ b

## mk-0

```math
\begin{aligned}a&=b\\c&=d\end{aligned}
```

## mk-1

```math
\mathop{\mathrm{argmin}}_x f
```

## mk-2

```math
\textcolor{blue}{x}
```

## mk-3

```math
{\color{red}x}
```

## mk-4

```math
\cancel{x}\;\boxed{x}\;\enclose{circle}{x}
```

## mk-5

```math
\underbrace{a+b}_{n}\xrightarrow{k}
```

## mk-6

```math
\text{✓}\;\text{если}
```

## mk-7

```math
\frac{dx}{dy}
```

## mk-8

```math
\lvert x \rvert
```

## mk-9

```math
\$5
```

## mk-10

```math
a<b
```

## mk-11

```math
a \lt b
```

## mk-12

```math
\sum_{\substack{i \lt n \\ j \lt m}} a
```

## mk-13

```math
\sum_{\substack{i < n \\ j < m}} a
```

## mk-14

```math
\ce{2H2 + O2 -> 2H2O}
```

## mk-15

```math
\pu{5 kg}
```

## mk-16

```math
\begin{pmatrix}1&2\\3&4\end{pmatrix}
```

## mk-17

```math
50\%\,\#1
```

## mk-18

```math
x \tag{1}
```

## mt-plain

$x^2$ $\frac{1}{2}$ ($x$) $a_1 + b_1$ $x$-th $x$, $x$. **$x$** *$x$*

## mt-not

"$x$" [$x$] 2$x$ x$y$ [$x$](https://github.com) $ x $

## mt-btq

"$`x`$" [$`x`$] 2$`x`$ x$`y`$ [$`x`$](https://github.com)

## mt-div

<div>$x$</div>

<div>

$x$

</div>

## mt-dollars

from $5, up to 10$ or <span>$</span>5, up to 10$; $5 and $10; $HOME and $PATH

## mt-list

- a

  ```math
  x
  ```

- b
  $$
  x
  $$

## mt-heading

### A $`x^2`$ b

## mt-table

| a |
|---|
| $`\lvert x \rvert`$ |
| $`\|x\|`$ |
| `a\|b` |

## mt-plus

```math
x

+ y
- z
```

## sx-html

<table><tr><td rowspan="2">r</td><td colspan="2">c</td></tr><tr><td>1</td><td>2</td></tr></table>

<mark>mark</mark> <ins>ins</ins> <kbd>Ctrl</kbd> + <kbd>C</kbd> <samp>done</samp> x<sub>i</sub><sup>2</sup> <code>x<sub>i</sub></code>

<p align="center">center</p>

<span style="color:red">red</span>

## sx-bold

**«text»**word и **«текст»**слово ~one~ ~~two~~ List<String>

## sx-list

- a
  - b

1. a
   - b

10. a
    - b

- [ ] \(Optional) text
- [x] done

- x

  <details>
  <summary><b>B</b> <code>c</code></summary>

  **in**

  </details>

## sx-alertbad

> [!NOTE] Title
> x

- a

  > [!NOTE]
  > x

> [!INFO]
> x

> [!note]
> lower

## sx-break

one
two\
three  
four

## sx-foot

a[^long-name] b[^none]

[^long-name]: note

## sx-anchor

<a name="own-anchor"></a>text [go](#own-anchor)

## co-fence

```js title="a.js" {1,3}
let x = 1
```

~~~js title=`a`
let x = 1
~~~

```js `a`
let x = 1
```



```
## co-ansi

```ansi
[31mred[0m [1;32mbold green[0m [44mbackground[0m
```

## co-table

| a | b |
|---|---|
| <pre lang="js">let a = 1<br>let b = 2</pre> | x |

## co-color

`#0969DA` `rgb(9, 105, 218)` `#fff`

## co-langs

```bash
make test # x
```

```console
$ ls -l
file
```

```pycon
>>> 1+1
2
```

```jsonc
{"a": 1} // x
```

```http
GET / HTTP/1.1
Host: a
```

```dotenv
A=1
```

```dockerfile
FROM a
```

```docker
FROM a
```

```text
a
```

```plaintext
a
```

```diff
@@ settings.py @@
- a
+ b
! c
# d
```

```regex
^a+$
```
