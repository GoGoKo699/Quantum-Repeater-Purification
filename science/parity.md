# How many parities identify a phase error?

A parity query asks for the XOR of selected bits of an unknown string. The next query can depend on all previous answers. [Purification](purification.md) uses one Bell pair per query, so a bound on the **longest** branch controls how many pairs survive even on a difficult input.

**Parity lemma.** Let $`S\subseteq\mathbb F_2^n`$ be known and let $`1\le d\le n`$. At most $`d`$ adaptive parity queries identify every promised $`x\in S`$ whenever

```math
|S|\le\left\lceil\frac{5}{9}2^d\right\rceil.
```

In particular, $`d=r+1`$ queries suffice for a list of $`\lceil 10\cdot 2^r/9\rceil`$ strings. The factor $`10/9`$ gives the extra room used at 90% fidelity. With zero queries a singleton suffices. The guarantee is about query count. Searching for the queries by enumerating parities and processing the list can take exponential classical work.

For example, take $`S=\{000,001,010,100\}`$. Ask for $`x_1+x_2`$ modulo two. Answer zero leaves $`000,001`$, so ask for $`x_3`$. Answer one leaves $`010,100`$, so ask for $`x_1`$. Two queries identify all four strings. This uses a sharper small case proved below.

The idea of adaptively splitting an error list appears in [Ambainis and Gottesman, Theorem 2](https://arxiv.org/pdf/quant-ph/0310097). Their result handles general Pauli errors. Here we prove the list size needed for binary phase labels.

## Splitting a list

Write $`m_d`$ for a sufficient list size at depth $`d`$, starting with $`m_0=1`$. Suppose $`M=m_{d-1}`$ is known. To certify $`m_d=m`$ with $`M\lt m\le 2M`$, it suffices to split every list of size $`m`$ into two parts of size at most $`M`$. A smaller list can be padded with distinct strings since $`m\le 2^d\le 2^n`$. If its size is already at most $`M`$, skip the split and use the smaller depth directly.

A splitting parity has a nonzero coefficient vector $`a`$. Complete it to a basis of linear forms, with $`a\cdot x`$ first. On either branch the other $`n-1`$ coordinates distinguish all strings in that branch. Recursion therefore works in dimension $`n-1`$ with depth $`d-1`$. In the skip case, keep the original dimension.

For a uniformly random $`a\in\mathbb F_2^n`$, let $`w`$ count the strings with answer one and put $`u=m-2w`$. Orthogonality of distinct binary characters gives

```math
\begin{aligned}
u &= \sum_{x\in S}(-1)^{a\cdot x},\\
\mathbb E_a u^2 &=m.
\end{aligned}
```

At $`a=0`$ the square is $`m^2\gt m`$, so some choice has $`|u|\lt\sqrt m`$. A failed split has a child of size at least $`M+1`$, hence $`|u|\ge 2M+2-m`$. The **ordinary rule** therefore takes $`m_d`$ to be the largest integer $`m`$ satisfying both inequalities

```math
m\le 2M,\quad m\le (2M+2-m)^2.
```

This is the recurrence of [Ambainis and Gottesman, Eqs. (14)–(17)](https://arxiv.org/pdf/quant-ph/0310097#page=9), written as an integer test. The strict discrepancy bound includes equality in the second test. The rule gives $`m_1=2`$ and $`m_2=4`$. We improve six steps to retain the desired fraction at all later depths.

## Six sharper splits

For each $`j`$ define the binary Krawtchouk polynomial $`K_j(w)`$ as the coefficient of $`z^j`$ in

```math
(1-z)^w(1+z)^{m-w}.
```

The product has one factor $`1+(-1)^{a\cdot x}z`$ per string. Averaging its degree-$`j`$ coefficient counts the $`j`$-element subsets whose strings XOR to zero. Thus $`\mathbb E K_j\ge0`$, and $`\mathbb E K_2=0`$ since the strings are distinct. In particular,

```math
K_2(w)=\frac{u^2-m}{2}.
```

Any positive multiple of $`K_2`$ minus a positive multiple of another $`K_j`$ has nonpositive mean. If that expression is strictly positive at every failed split, at least one parity must succeed. All indices used below are even, so swapping $`w`$ with $`m-w`$ preserves the expression. We need only check $`w\le m-M-1`$.

* For $`m=8`$, $`M=4`$, the values of $`K_2-3K_8`$ at $`w=0,1,2,3`$ are $`25,17,1,1`$.
* For $`m=15`$, $`M=8`$, the values of $`9K_2-2K_{12}`$ at $`w=0,\ldots,6`$ are $`35,1239,191,411,139,15,7`$.

For the four remaining cases use the coefficient one degree below the leading term, $`K_{m-1}=(-1)^w u`$. The test is

```math
K_2-K_{m-1}=\frac{u^2-m}{2}-(-1)^w u.
```

| Depth | $`M`$ | $`m`$ | Last bad $`w`$ | Minimum |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 15 | 27 | 11 | 4 |
| 7 | 49 | 91 | 41 | 4 |
| 8 | 91 | 171 | 79 | 12 |
| 10 | 325 | 627 | 301 | 24 |

The fourth column gives the last failed $`w`$ below half, which is odd in every row. There $`u`$ takes its smallest positive failure value $`u_0=2M+2-m`$. The preceding even $`w`$ gives $`u_0+2`$ and the same test value. For each parity of $`w`$ the test increases with $`u\ge u_0`$. This proves the minima in the table.

## Keeping the fraction above five ninths

Use the six sharper splits at the indicated depths and the ordinary rule everywhere else. The first values are

| Depths | Sufficient list sizes in order |
| --- | --- |
| 0–4 | 1, 2, 4, 8, 15 |
| 5–8 | 27, 49, 91, 171 |
| 9–12 | 325, 627, 1221, 2395 |
| 13–16 | 4723, 9351, 18567, 36943 |

Put $`b_d=m_d/2^d`$. This sequence is nonincreasing since $`m_d\le 2m_{d-1}`$. At an ordinary step the integer $`\lceil 2M-\sqrt{2M}\rceil`$ passes both tests in the ordinary rule. Consequently for $`d\ge17`$,

```math
\begin{aligned}
b_{d-1}-b_d
&\le \sqrt{b_{d-1}}\,2^{-d/2}\\
&\le \sqrt{b_{16}}\,2^{-d/2}.
\end{aligned}
```

The sum of $`2^{-d/2}`$ from $`d=17`$ onward equals $`(1+\sqrt 2)/256`$. Using $`\sqrt{b_{16}}\lt 0.752`$ and $`\sqrt{2}\lt 1.415`$ gives, for every depth,

```math
b_d\ge\frac{36943}{65536}
-\frac{0.752\cdot 2.415}{256}
\gt \frac59.
```

Since $`m_d`$ is an integer, it covers the ceiling in the lemma. The argument guarantees a sufficient size without asserting optimality.
