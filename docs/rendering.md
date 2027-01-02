# Rendering test, temporary

### cancel

```math
\cancel{x} + \bcancel{y} + \xcancel{z}
```

### boxed

```math
\boxed{x + 1}
```

### enclose

```math
\enclose{circle}{x}
```

### sout

```math
\enclose{horizontalstrike}{x}
```

### underbrace

```math
\underbrace{a+b}_{n} \overbrace{c+d}^{m}
```

### xarrow

```math
\xrightarrow{k} \xleftarrow[u]{o}
```

### ce

```math
\ce{2H2 + O2 -> 2H2O}
```

### ce2

```math
\ce{A <=>[\text{top}][\text{bottom}] B}
```

### pu

```math
\pu{5 kg m//s2}
```

### color

```math
{\color{red}x} + \textcolor{blue}{y}
```

### cd

```math
\begin{CD}
A @>a>> B \\
@VVV @VVV \\
C @>>> D
\end{CD}
```

### cases

```math
f(x) = \begin{cases}
1 & x > 0 \\
0 & \text{otherwise, long}
\end{cases}
```

### pmatrix

```math
\begin{pmatrix}
1 & 200 \\
-3 & 4
\end{pmatrix}
```

### bmatrix-dots

```math
\begin{bmatrix}
a_{11} & \cdots & a_{1n} \\
\vdots & \ddots & \vdots \\
a_{m1} & \cdots & a_{mn}
\end{bmatrix}
```

### augmented

```math
\left[\begin{array}{cc|c}
1 & 2 & 3 \\
4 & 5 & 6
\end{array}\right]
```

### gather

```math
\begin{gather}
a = b \\
ccc = ddd
\end{gather}
```

### align-env

```math
\begin{align}
a + 1 &= b \\
c &= d
\end{align}
```

### align-tagged

```math
\begin{align}
a &= b \tag{1} \\
c &= d \tag{2}
\end{align}
```

### num-text

```math
a = b \qquad \text{(1)}
```

### aligned-left

```math
\begin{aligned}
& x + 1 = 2 \\
& x = 1
\end{aligned}
```

### letters

```math
\mathbb{R}\ \mathcal{O}\ \mathfrak{g}\ \boldsymbol{x}\ \mathbf{v}\ \mathrm{d}\ \mathsf{s}\ \mathtt{t}\ \text{текст}
```

### accents

```math
\vec{v}\ \hat{x}\ \widehat{abc}\ \bar{x}\ \overline{AB}\ \tilde{x}\ \dot{x}\ \underline{u}\ \overrightarrow{AB}
```

### big

```math
\left( \frac{a}{b} \right) \bigg( x \bigg) \left\{ \frac{1}{2} \right\} \left| \frac{x}{y} \right|
```

### sum

```math
\sum_{i=1}^{n} i \quad \prod_{i} x_i \quad \int_0^\infty e^{-x^2}\,dx \quad \lim_{x \to 0} f \quad \oint \iint
```

### roots

```math
\sqrt{x} \sqrt[3]{x + 1} \frac{a}{b} \dfrac{a}{b} \tfrac{a}{b} \cfrac{1}{1 + \cfrac{1}{x}}
```

### binom

```math
\binom{n}{k} \overset{!}{=} \underset{x}{\max} \stackrel{d}{=}
```

### hspace

```math
a \quad b \qquad c \hspace{3em} d \, e
```

### proof

```math
a \iff b \quad \therefore \quad \blacksquare \quad \square
```

### logic

```math
\forall x \in \mathbb{N}\ \exists y : x \le y \land \lnot (x \ne y)
```

### rule

```math
\rule{3em}{2pt}
```

### table-hline-only

```math
\begin{array}{cc}
\hline
a & b \\
\hline
c & d \\
\hline
\end{array}
```

### split-long

```math
\begin{aligned}
y &= a + b + c \\
&\quad + d + e
\end{aligned}
```
