# Rendering check 3

## pre

| a |
|---|
| <pre lang="js">let a = 1&#10;let b = 2</pre> |

## math

```math
a < b \quad a \lt b
```

$`a<b`$ and "$`x`$"

## star

one *$x$* two

one **$x$** two

one _$x$_ two

one *$`x`$* two

## latin

a$`x`$ one

$`x`$b two

$x$'s three

## dd

text
$$
x
$$

text

$$
x
$$
after

## mm-path

```mermaid
flowchart LR
  a["/src/app"] --> b["f(x)"] -->|"g(x)"| c{"h(x)?"}
```

## mm-kw

```mermaid
flowchart LR
  a --> End --> styleNode --> class1
```

## mm-trap

```mermaid
flowchart LR
  a[/in/] --> b[\out\] --> c{{x}} --> d@{ shape: doc, label: "D" }
```

## mm-label

```mermaid
flowchart LR
  a[the class style] --> b
```
