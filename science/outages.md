# What if the links also lose pairs?

Each of $`L`$ independent links tries to supply $`n`$ pairs. Every pair independently survives with probability $`0\lt\eta\lt1`$, with the outcome announced to the stations. Each survivor has an independent phase flip with probability $`0\lt p\lt1/2`$. Loss supplies no entanglement. Retain the [general network operations](model.md), fixed output count, and unconditional joint Bell overlap $`1/2\le f\lt1`$. Let $`K_f`$ be the optimal number of delivered Bell pairs.

## A finite list calculation including the flags

Replace every missing pair locally by the equal mixture of $`00`$ and $`11`$, using shared classical randomness. This is also a Bell pair with a fair unknown phase bit in its density-matrix representation. The replacement costs no entanglement. Its preparation record can be forgotten. Conditional on survival count $`m`$, the local word distribution has $`m`$ phase bits with error $`p`$ and $`n-m`$ fair bits.

Let $`G_m(s)`$ be the mass of the first $`s`$ most likely words of the $`m`$ biased bits alone, interpolating linearly and saturating at one. Include $`G_0(s)=\min(1,s)`$ for $`s\ge0`$. Averaging the list mass of the padded block gives

```math
H_n(s)=\mathbb E_{m\sim\mathrm{Bin}(n,\eta)}
G_m(s\,2^{m-n}).
```

For any proposed integer $`0\le k\le n-1`$,

```math
H_n(2^{n-k-1})^L\ge f\ \Longrightarrow\ K_f\ge k,
\qquad
K_f\ge k\ \Longrightarrow\ H_n(2^{n-k}/f)^L\ge f.
```

For sufficiency use the [parity protocol](purification.md) on the top list of the indicated size for the **actual** local flags. Link lists succeed independently. For necessity condition on all flags and use the [uniform-list decomposition](converse.md) on the padded laws. The conditional cut bound is still the minimum over links of $`Y_i=\min(1,2^{n-k}/R_i)`$ with random prefix length $`R_i`$. The protocol is free to use the flags. Averaging over both flags and prefix lengths preserves independence between the $`Y_i`$. Applying the product inequality there to these unconditional variables gives the second test. Averaging a separate guarantee at a prescribed conditional fidelity would not justify this step.

## The joint fluctuation

Write $`h_2`$ for binary entropy in bits and $`D(x\Vert y)`$ for binary relative entropy in nats. For $`0\lt R\lt\eta(1-h_2(p))`$ define

```math
\begin{aligned}
I(R)&=\min_{0\le b\le1}\{D(b\Vert\eta)+b\,J(R/b)\},\\
J(r)&=
\begin{cases}
D(h_2^{-1}(1-r)\Vert p),&0\le r\lt 1-h_2(p),\\
0,&r\ge1-h_2(p).
\end{cases}
\end{aligned}
```

Take the inverse entropy on $`[0,1/2]`$ and the second term equal to zero at $`b=0`$. For $`k=\lfloor nR\rfloor`$ and either fixed list multiplier $`c\gt0`$,

```math
1-H_n(c\,2^{n-k})=\exp[-n I(R)+o(n)] .
```

To see this, take any sequence $`m/n\to b`$. A specified survivor count costs exponent $`D(b\Vert\eta)`$ by binomial type bounds. Conditional on this count, the list fits $`c\,2^{m-k}`$ words. When $`b\gt R`$, the largest complete Hamming ball it fits has relative radius tending to $`h_2^{-1}(1-R/b)`$ by the entropy bounds on binomial volumes. The missing mass lies between the two binomial upper tails obtained by including or excluding the next shell. Both have exponent per survivor $`J(R/b)`$, including zero when the radius is at or below $`p`$. If $`b\le R`$ the list contains at most a subexponential number of words, giving missing-mass exponent zero. This also holds at $`b=0`$ since the interpolated list size then vanishes. There are only $`n+1`$ counts. Rounding a minimizing $`b`$ and taking a convergent subsequence of dominant terms gives the claimed exponent.

## How far a positive rate reaches

If $`\ln L/n\to\alpha`$, the limiting rate is the supremum of the above positive $`R`$ satisfying $`I(R)\gt\alpha`$, with empty supremum taken as zero. Indeed the finite tests give success tending to one below the boundary and rule out the stipulated overlap above it. The function $`I`$ is continuous and strictly decreasing up to the zero at $`\eta(1-h_2(p))`$. For strictness take a minimizing $`b`$ at the smaller rate. If its phase exponent is positive, increasing the rate lowers it strictly. Otherwise $`b\le R/(1-h_2(p))\lt\eta`$ and one can increase $`b`$ slightly at the larger rate, keeping the phase exponent zero and decreasing the first term. Rates strictly above the zero fail even on a typical single link by the same volume estimate and concentration. These arguments settle the limiting rate without assigning a finite-block success at the equality point.

Sending $`R\downarrow0`$ gives

```math
\alpha_c=\min_b\{D(b\Vert\eta)+bD(1/2\Vert p)\}
=-\ln(1-\eta+2\eta\sqrt{p(1-p)}).
```

The limit follows by continuity on positive $`b`$ and boundedness of $`J`$ near the zero-count boundary. The minimizer has $`b/(1-b)=2\eta\sqrt{p(1-p)}/(1-\eta)`$. At $`\eta=0.8,p=0.1`$ the critical exponent is $`-\ln(0.68)\simeq0.386`$, below both the all-lost cost $`-\ln(0.2)`$ and the typical-count phase cost $`0.8\ln(5/3)\simeq0.409`$. Partially depleted links carry the decisive fluctuation.

The [fixed-chain capacity comparison](https://arxiv.org/abs/1601.00966) uses a different limit. This calculation retains exponential distance, ideal local operations, free classical messages and possibly exponential classical list decoding. It allows neither unflagged losses nor cross-link correlations.

## Reproduce the finite check

From the repository root use Python 3.10 or newer. Run the [standard-library calculation](../verification/check_outages.py) with `python3 verification/check_outages.py`. Its final line ends in `OK`. The finite lists are exact. The scan of the critical survivor fraction is a numerical check of the analytic minimization.

[Learning route](../learning/SOURCE_BRIDGE.md) · [Project overview](../README.md)
