# How much can coordination add?

A repeater between two noisy links can work on all its qubits at once. It can wait to hear from distant stations before choosing its next operation. How much more entanglement can this freedom deliver than making good pairs on each link first?

The answer below concerns a **fixed supply**. Even a small error on each link could matter when a chain has a million links. An asymptotic rate with the length held fixed leaves this question open.

## Supply and allowed operations

There are $`L\ge1`$ links joining successive stations numbered zero through $`L`$. Link $`i`$ supplies $`n_i\ge1`$ qubit pairs shared between its two stations. Write $`\Phi_k`$ for the projector onto $`k`$ standard Bell pairs. For a block of size $`n`$ with phase label $`x\in\mathbb F_2^n`$, the state vector is

```math
|\phi_x\rangle=2^{-n/2}\sum_{z\in\mathbb F_2^n}
(-1)^{x\cdot z}|z\rangle|z\rangle .
```

The dot product is binary. Start with $`n`$ Bell pairs and apply a Pauli $`Z`$ on one side of each pair marked by a one. The stations know the law $`P_i`$ of the label but receive no record of its realization. Each block is the classical mixture

```math
\rho_i=\sum_x P_i(x)|\phi_x\rangle\langle\phi_x|.
```

The input is the tensor product of these blocks. Link sizes and laws may differ. **Independence is between links.** Within one link even a single random bit controlling every phase flip is allowed.

* A general protocol uses local operations and classical communication (LOCC). Every station can act jointly on all systems it holds, use local ancillas and ideal storage, and exchange messages in either direction. The stations have no extra shared entanglement or quantum channels. Local operations are ideal.
* A separate protocol first processes each link using only its two ends and its own classical transcript. Each link returns the same prescribed number of pairs. Intermediate stations then perform Bell measurements on matching pairs. The endpoints apply the indicated Pauli corrections.
* The endpoint output always has a prescribed size. The score $`F_k=\mathrm{Tr}(\Phi_k\rho_{\rm out})`$ averages over **every** trial, including unsuccessful decodes. This is the squared fidelity of the complete output with its pure target. A single wrong Bell label makes an otherwise perfect product orthogonal to the target. The empty output has score one.

For fixed $`f`$ let $`K_f`$ and $`K_f^{\rm sep}`$ denote the maximum integer outputs meeting $`F_k\ge f`$ for general and separate protocols, respectively. The superscript denotes separate link processing. The comparison also holds if attainability is defined using suprema of overlaps, because the converse bounds those suprema directly.

## Finite-chain theorem

For every such supply and $`1/2\le f\le1`$,

```math
0\le K_f-K_f^{\rm sep}\le
\begin{cases}
2,&1/2\le f\lt 9/10,\\
1,&9/10\le f\le1.
\end{cases}
```

The loss counts **end-to-end output pairs once for the whole chain**. The fidelity requirement stays fixed. These are sufficient bounds on the loss. The proof does not show either constant to be necessary. If the optimum is already small, an additive bound can be vacuous. The [last-pair argument](distance.md#the-final-pair) treats a regime where a single pair matters.

## How to read the proof

1. [The converse](converse.md) decomposes each distribution into uniform lists of random size. A cut chosen after conditioning on those sizes bounds what any protocol can deliver. An inequality for independent variables converts that bound into fixed lists whose joint probability is at least the required fidelity.
2. [The parity lemma](parity.md) fits those lists into a bounded number of adaptive questions. Six finite polynomial inequalities sharpen the counting argument enough for the one-pair result.
3. [The protocol](purification.md) spends one noisy pair per question and swaps the corrected outputs. This completes the theorem and explains what fails with shared noise.
4. [Distance and reliability](distance.md) specialize the result to independent, identically distributed flips. The largest error count across a long chain sets a quantile that predicts the yield.

See [related work](../references/RELATED_WORK.md) for the single-link ingredients and previous chain models. [Finite checks](../verification/README.md) include a two-link amplitude calculation. The resource counted here is the number of supplied pairs. Listing likely strings can be computationally expensive, and the model assigns no duration to messages or gates.
