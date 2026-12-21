# From any protocol to fixed local lists

A cut through one link gives a bottleneck bound. Repeating an identical link leaves this bound unchanged, even if we add a million links. To see an accumulation of errors we need to choose the cut **inside** an average.

Fix $`k`$ output pairs in the [chain model](model.md). On link $`i`$, put $`M_i=2^{n_i-k}`$ and sort the labels in decreasing order of probability. Let $`G_i(s)`$ be the mass in the first $`s`$ positions. Interpolate linearly between integers, with $`G_i(0)=0`$, and saturate at one beyond the list.

**List converse.** If a joint Bell overlap of at least $`f\gt0`$ is possible, then

```math
\prod_{i=1}^{L}G_i(M_i/f)\ \ge\ f.
```

Rounding each argument up therefore gives ordinary lists containing all true labels simultaneously with probability at least $`f`$. These lists can be calculated before any operation. The proof imposes no independence on the steps or outcomes of the protocol.

## A random list for each link

For one sorted law write $`p_1\ge\cdots\ge p_N`$, where $`N=2^n`$, and append $`p_{N+1}=0`$. Draw a positive integer $`R`$ with probabilities

```math
\Pr(R=r)=r(p_r-p_{r+1}),\qquad 1\le r\le N.
```

Now draw uniformly among the first $`R`$ positions. Position $`j`$ receives probability $`\sum_{r\ge j}(p_r-p_{r+1})=p_j`$, which also proves normalization. For instance, probabilities $`(1/2,1/4,1/4,0)`$ correspond to choosing a singleton a quarter of the time and a three-element list otherwise. By conditioning on the random length,

```math
G(s)=\mathbb E\min(1,s/R).
```

Use independent lengths $`R_i`$ across links. These variables only describe a decomposition of the input density matrix. The stations have no access to them.

## A cut for each realization

Condition on all lengths. Across link $`i`$ the conditional block is the uniform mixture of the first $`r_i`$ phase states. Suppress the index. The mixture of **all** states is

```math
\begin{aligned}
\tau&=\frac1N\sum_x|\phi_x\rangle\langle\phi_x|\\
&=\frac1N\sum_z |z,z\rangle\langle z,z|.
\end{aligned}
```

The phase sum cancels the off-diagonal terms, so this state is separable. The conditional mixture is bounded above in positive operator order by $`(N/r)\tau`$, since adding the omitted projectors gives that operator. This comparison uses the complete-dephasing test underlying the [single-link converse](../references/RELATED_WORK.md#from-one-link-to-a-chain).

Replace the block by $`\tau`$ while leaving every other conditional block unchanged. Each remaining link lies entirely on one side of the cut. The new input is separable across the cut and stays so under LOCC. Its endpoint overlap is at most $`2^{-k}`$. Indeed the amplitude of a normalized product vector against a maximally entangled vector in dimension $`2^k`$ is at most $`2^{-k/2}`$ by Cauchy–Schwarz. Convexity covers mixtures.

The original protocol, averaged over all its branches, is a positive trace-preserving map. Apply it to the operator comparison and take the target overlap. For this tuple of lengths the score is at most $`M_i/r_i`$ for **each** link, and at most one. Consequently, with $`Y_i=\min(1,M_i/R_i)`$,

```math
F_k\le C,\qquad C=\mathbb E\min_i Y_i .
```

This holds also for the supremum over protocols. Minimizing before averaging is valid because each comparison bounds the same conditional output. In particular $`f\le M_i`$ for each link whenever $`C\ge f`$. The remaining problem is to turn this upper bound into a simultaneous success probability.

## Preserving the fidelity threshold

For independent variables $`Y_i\in[0,1]`$ with $`C\ge f\gt0`$, we prove

```math
P=\prod_i\mathbb E\min(1,Y_i/f)\ \ge\ C .
```

Write $`g_i(t)=\Pr(Y_i\ge t)`$, $`g(t)=\prod_i g_i(t)`$ and $`A=g(f)`$. By independence and integration of the tail,

```math
C=\int_0^1 g(t)\,dt,\qquad
P=\prod_i\frac1f\int_0^f g_i(t)\,dt .
```

If $`C\le A`$, then $`P\ge A`$ by monotonicity. Otherwise $`A\lt1`$ and $`A\gt0`$, since a minimum strictly below $`f`$ almost surely would have expectation below $`f`$.

Let $`\mathcal L(a,b)=\int_0^1 a^{1-u}b^u\,du`$ for positive arguments. It is increasing in each argument, homogeneous, and equals $`(b-a)/\ln(b/a)`$ for distinct arguments. Convexity bounds the exponential by its chord on the interval from $`\ln A`$ to zero. Thus on $`[0,f]`$,

```math
g(t)\le A+\mathcal L(A,1)\ln(g(t)/A).
```

Above $`f`$ simply use $`g(t)\le A`$. Applying Jensen's inequality to the logarithm of each factor gives

```math
\begin{aligned}
\int_0^f\ln g(t)\,dt &\le f\ln P,\\
C-A &\le f\mathcal L(A,1)\ln(P/A).
\end{aligned}
```

The coefficient is $`\mathcal L(fA,f)\le\mathcal L(A,C)`$ because $`f\le1`$ and $`f\le C`$. Since $`P\ge A`$, division gives

```math
\ln(C/A)\le\ln(P/A).
```

This proves the inequality. Finally $`\mathbb E\min(1,Y_i/f)=G_i(M_i/f)`$ by the random-list representation. The list converse follows. The [purification protocol](purification.md) uses the rounded lists and never needs to detect whether a label is on its list.
