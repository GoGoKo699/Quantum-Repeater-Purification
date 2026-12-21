# How far can a block of pairs reach?

Suppose each of the $`L`$ links in the [chain model](model.md) supplies $`n`$ pairs, with $`n`$ a positive integer. Each pair suffers a phase flip independently with probability $`0\lt p\lt 1/2`$. Fix $`1/2\le f\lt1`$. Write $`K_f(n,L)`$ for the largest number of end-to-end pairs attainable at joint Bell overlap at least $`f`$, allowing zero pairs.

The relevant error count is the **maximum over the chain**. A single-link quantile at confidence $`f^{1/L}`$ determines the optimum up to a bounded number of output pairs, even when the length grows exponentially. This quantile describes the supply. The repeater nodes need no measurement revealing that maximum.

## Finite chain

Let $`W\sim\mathrm{Bin}(n,p)`$. Define the binomial probability and the number of strings in a Hamming ball by

```math
B_j=\Pr(W\le j),\qquad V_j=\sum_{a=0}^j\binom na.
```

Set $`B_{-1}=V_{-1}=0`$. Write $`G(s)`$ for the total probability of the $`s`$ most likely phase strings, saturated at one. Since probabilities decrease with weight, $`G(V_j)=B_j`$. Define

```math
\begin{aligned}
t&=\min\{j:B_j^L\ge f\},\\
s_f&=\min\{s\in\mathbb N:G(s)^L\ge f\}.
\end{aligned}
```

Only the last weight class can be partly included. In particular,

```math
s_f=V_{t-1}+\left\lceil
\frac{f^{1/L}-B_{t-1}}{p^t(1-p)^{n-t}}
\right\rceil .
```

**Finite bound.** Put $`a=\lceil\log_2 s_f\rceil`$. Then

```math
\max\{0,n-a-1\}\le K_f(n,L)\le n-a+1.
```

For the lower bound, [adaptive parity purification](purification.md) with $`k\le n-1`$ retains $`k`$ pairs at joint overlap at least $`G(2^{n-k-1})^L`$. Use $`k=n-a-1`$ if positive. For the upper bound, the [list converse](converse.md) for any feasible $`k`$ gives

```math
s_f\le \left\lceil 2^{n-k}/f\right\rceil .
```

For $`k\le n+1`$ this is at most the integer $`2^{n-k+1}`$. Larger outputs violate the cut bound $`f\le 2^{n-k}`$. Thus the two-pair window compares a concrete separate-link strategy to all allowed protocols.

**Example.** Take $`n=256`$, $`p=1/10`$ and $`f=0.99`$. The following bounds use the actual threshold in the converse. Put $`b(s)=1-G(s)`$ and $`u=\lceil100\cdot2^{d-1}/99\rceil`$.

| Links | $`d`$ | $`L b(2^d)`$ | $`L b(u)`$ | Pairs at 99% overlap |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 149 | 0.00916928 | 0.01253548 | 106 to 107 |
| 1,000,000 | 191 | 0.00594390 | 0.01047617 | 64 to 65 |

The decimals are rounded. Both tests can use integer arithmetic. Fill a list by increasing $`j`$, assigning each of the $`\binom{256}{j}`$ entries numerator $`9^{256-j}`$ over $`10^{256}`$. Both rows have $`L b(2^d)\le 1/100`$, enough by the union bound for $`k=255-d`$. Both have $`L b(u)\gt1/99`$, ruling out $`k=257-d`$ since $`G(u)^L\le 1/(1+L b(u))`$. These pair counts allow exponentially costly list design and decoding.

## From the quantile to a rate

Uniformly over all positive integer lengths,

```math
K_f(n,L)=n-\log_2 V_t+O(1).
```

Here the bounded error depends only on $`p`$. Indeed $`V_{t-1}\lt s_f\le V_t`$, and $`t\ge np/2`$ for all sufficiently large $`n`$ by concentration and $`B_t\ge1/2`$. Thus $`V_t/V_{t-1}\le1+(n-t+1)/t`$ is bounded. The finite bound absorbs rounding and the remaining finitely many block sizes.

Use binary entropy $`h_2`$ in bits and relative entropy $`D`$ in nats. Write

```math
\begin{aligned}
H(x)&=(\ln 2)h_2(x),\\
D(x)&=x\ln\frac{x}{p}+(1-x)\ln\frac{1-x}{1-p},\\
\alpha_c&=D(1/2).
\end{aligned}
```

If $`(\ln L)/n\to\alpha`$, then

```math
\lim_{n\to\infty}\frac{K_f(n,L)}n=
\begin{cases}
1-h_2(q),&0\le\alpha\lt\alpha_c,\\
0,&\alpha\ge\alpha_c ,
\end{cases}
```

where $`q\in[p,1/2)`$ solves $`D(q)=\alpha`$ in the positive-rate case.

Two shell estimates give the rate and its finite-size corrections. For $`x=j/n`$ in a compact subinterval of $`(p,1)`$,

```math
\ln(1-B_j)=-nD(x)-\tfrac12\ln n+O(1).
```

For $`x`$ in a compact subinterval of $`(0,1/2)`$,

```math
\ln V_j=nH(x)-\tfrac12\ln n+O(1).
```

Stirling's formula gives the estimates for a single boundary shell. In the first estimate, successive binomial probabilities have ratio $`(n-j)p/((j+1)(1-p))`$ at the boundary, bounded below away from zero and above away from one. The ratios decrease into the upper tail. In the second, sum backwards using the ratio $`j/(n-j+1)`$. The geometric sums change the logarithms by bounded amounts.

For $`\alpha\gt0`$, a fixed $`x\gt p`$ below one has $`B_{\lfloor nx\rfloor}^L\to 1`$ when $`D(x)\gt\alpha`$ and limit zero when $`D(x)\lt\alpha`$. This follows by comparing $`L(1-B_{\lfloor nx\rfloor})`$ to one. Monotonicity of $`D`$ above $`p`$ pins $`t/n\to q`$ below the critical exponent. At $`\alpha=0`$, the same upper estimate and the law of large numbers give $`t/n\to p`$. At or above $`\alpha_c`$, the quantile eventually exceeds every fixed fraction below one half. Taking that fraction up to one half in the volume estimate gives zero rate.

## Corrections at finite block size

**Fixed length.** For constant $`L`$, let $`z=\Phi^{-1}(f^{1/L})`$ with $`\Phi`$ the standard normal distribution function. Then

```math
\begin{aligned}
K_f(n,L)={}&n[1-h_2(p)]\\
&-z\sqrt{np(1-p)}\log_2\frac{1-p}{p}\\
&+\tfrac12\log_2 n+O(1).
\end{aligned}
```

The Berry–Esseen bound for a sum of independent Bernoulli variables gives a uniform distribution-function error $`O(n^{-1/2})`$ after standardization. The normal density is positive at the fixed quantile. Applying the bound at $`t`$ and $`t-1`$ gives $`t=np+z\sqrt{np(1-p)}+O(1)`$. Expand the log volume there.

**Exponential length.** Suppose $`\ln L=n\alpha+O(1)`$ with $`0\lt\alpha\lt\alpha_c`$. With $`q`$ as above,

```math
\begin{aligned}
K_f(n,L)={}&n[1-h_2(q)]\\
&+\frac{1+H'(q)/D'(q)}{2}\log_2 n+O(1).
\end{aligned}
```

Here $`H'(q)=\ln((1-q)/q)`$ and $`D'(q)=\ln(q(1-p)/(p(1-q)))`$. Indeed $`1-f^{1/L}\sim(-\ln f)/L`$ lies between the upper tails at $`t`$ and $`t-1`$. Applying the tail estimate at both adjacent integers gives

```math
nD(t/n)=n\alpha-\tfrac12\ln n+O(1).
```

The derivative of $`D`$ stays positive near $`q`$, first giving $`t-nq=O(\ln n)`$. Taylor expansion now yields

```math
t=nq-\frac{\ln n}{2D'(q)}+O(1).
```

Inserting this shift into the log volume gives the extra term beyond half a logarithm. Both expansions have bounded remainders since $`(\ln n)^2/n\to0`$.

## Reliability at a prescribed output rate

Fix $`0\lt R\lt1-h_2(p)`$, take $`k=nR+O(1)`$ integer, and let $`F^*`$ be the supremum joint overlap for that output. Define $`q_R\in(p,1/2)`$ by $`h_2(q_R)=1-R`$ and put

```math
\begin{aligned}
\beta&=\tfrac12\left(1+\frac{D'(q_R)}{H'(q_R)}\right),\\
A_n&=n^{-\beta}e^{-nD(q_R)}.
\end{aligned}
```

Then, uniformly in $`L`$ as $`n`$ grows,

```math
1-F^*=\Theta(\min\{1,L A_n\}).
```

In particular, when $`L A_n\to0`$, the loss of overlap scales linearly in chain length up to constant factors. The bound describes the order of the loss, without determining its limiting constant.

**Proof.** Put $`M=2^{n-k}`$. For either $`s=M/2`$ or $`s=2M`$, let $`j`$ be the first index with $`V_j\ge s`$. The log volume estimate first gives $`j/n\to q_R`$ by bracketing with fixed fractions just below and above $`q_R`$. Since $`\ln s=nH(q_R)+O(1)`$, the estimates at $`j-1`$ and $`j`$ give

```math
j=nq_R+\frac{\ln n}{2H'(q_R)}+O(1).
```

The miss probability $`1-G(s)`$ lies between $`1-B_j`$ and $`1-B_{j-1}`$. Substitution in the tail estimate gives $`1-G(s)=\Theta(A_n)`$ in both cases. The protocol and the converse above imply

```math
G(M/2)^L\le F^*\le\max\{1/2,G(2M)^L\}.
```

Indeed every threshold strictly between one half and an achieved overlap is subject to the converse with list size at most $`2M`$. For $`0\le b\le1`$, the quantity $`1-(1-b)^L`$ lies between $`Lb/(1+Lb)`$ and $`\min\{1,Lb\}`$. This gives the claimed order even with the cap of one half on the converse loss.

## The final pair

At a target $`f\gt1/2`$, zero rate can mean very different outcomes.

* If $`\ln L=n\alpha_c+O(1)`$, then **exactly one pair** is attainable for all sufficiently large $`n`$.
* If $`\liminf (\ln L)/n\gt\alpha_c`$, then eventually **no pair** is attainable.

At the critical length, the tail argument still applies with $`q=1/2`$. Indeed fractions just below and just above one half bracket the quantile, and $`D'(1/2)\gt0`$. Thus $`t=n/2+O(\ln n)`$. Both $`V_{t-1}/2^n`$ and $`V_t/2^n`$ tend to one half by the central limit theorem for fair bits. So $`s_f/2^n\to1/2`$. Two pairs would require $`s_f/2^n\le1/(4f)+2^{-n}`$, impossible in this limit.

For the matching protocol, measure $`n-1`$ relative parities $`x_1\oplus x_j`$ on each link using the bilateral operations in [purification](purification.md). The two possible phase strings are complements. Correct according to the lighter one, breaking ties arbitrarily, and swap the remaining pairs. The probability that at least one link decodes incorrectly is at most

```math
L\Pr(W\ge n/2)=O(n^{-1/2})
```

by the boundary shell estimate. This direct protocol resolves the final pair despite the additive uncertainty of the general list bounds.

Above the critical exponent, some fixed fraction larger than one half lies below $`t/n`$ eventually. The fair-bit law of large numbers gives $`s_f/2^n\to1`$, but one pair would require $`s_f/2^n\le1/(2f)+2^{-n}`$. The strict threshold matters here since local preparation alone achieves overlap one half with one Bell pair.

**Finite endpoint check.** For $`n=256`$, $`p=1/10`$ and $`f=9/10`$, the critical exponent is $`\ln(5/3)`$. At $`L=\lfloor(5/3)^{256}\rfloor`$, the one-pair protocol has error at most $`L\Pr(W\ge128)\lt0.056`$. Two pairs would require a list of size at most $`u_2=\lceil10\cdot2^{254}/9\rceil`$, but $`L b(u_2)\gt867`$. At $`L=2^{256}`$, even the one-pair list $`u_1=\lceil10\cdot2^{255}/9\rceil`$ gives $`L b(u_1)\gt10^{17}`$. Both converse tests use $`G(u)^L\le1/(1+L b(u))`$ as in the table. The [verification notes](../verification/README.md) give the reproducible checks.
