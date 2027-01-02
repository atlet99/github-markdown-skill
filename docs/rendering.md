# Rendering test, temporary

### hl-newline

```math
\begin{array}{cc}
a & b \\
\hline
c & d
\end{array}
```

### hl-sameline

```math
\begin{array}{cc}
a & b \\ \hline
c & d
\end{array}
```

### hl-0pt

```math
\begin{array}{cc}
a & b \\[0pt]
\hline
c & d
\end{array}
```

### hl-space

```math
\begin{array}{cc}
a & b \\ 
\hline
c & d
\end{array}
```

### hl-cr

```math
\begin{array}{cc}
a & b \cr
\hline
c & d
\end{array}
```

### hl-comment

```math
\begin{array}{cc}
a & b \\%
\hline
c & d
\end{array}
```

### hl-brace

```math
\begin{array}{cc}
a & b \\{}
\hline
c & d
\end{array}
```

### hl-oneline

```math
\begin{array}{cc} a & b \\ \hline c & d \end{array}
```

### hl-inline

$`\begin{array}{cc} a & b \\ \hline c & d \end{array}`$

### hl-dollars

$$
\begin{array}{cc}
a & b \\
\hline
c & d
\end{array}
$$

### cd-cr

```math
\begin{CD}
A @>a>> B \cr
@VVV @VVV \cr
C @>>> D
\end{CD}
```

### cd-sameline

```math
\begin{CD}
A @>a>> B \\ @VVV @VVV \\ C @>>> D
\end{CD}
```

### pm-cr

```math
\begin{pmatrix}
1 & 200 \cr
-3 & 4
\end{pmatrix}
```

### pm-sameline

```math
\begin{pmatrix} 1 & 200 \\ -3 & 4 \end{pmatrix}
```

### uni

```math
x \in ℝ \quad ℕ ℤ ℚ ℂ \quad 𝒪(n) \quad 𝔤 \quad 𝐯 \quad 𝒙
```

### uni-inline

For $`x \in ℝ`$ and $x ∈ ℝ$ and $`\mathbb{R}`$.

### pmb

```math
\pmb{x} \quad {\bf x} \quad \boldsymbol{\alpha} \quad \text{\textbf{b}} \quad \textbf{bold text} \quad \textit{it}
```

### mid

```math
\left[
\begin{matrix} 1 & 2 \\ 4 & 5 \end{matrix}
\;\middle|\;
\begin{matrix} 3 \\ 6 \end{matrix}
\right]
```

### strike-alt

```math
\overline{\underline{|\,x+1\,|}} \quad \not{x}
```

### cases-ok

```math
f(x) = \begin{cases} 1 & x > 0 \\ 0 & \text{otherwise} \end{cases}
```
