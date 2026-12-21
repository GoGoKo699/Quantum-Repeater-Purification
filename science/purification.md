# Purify each link, then swap

Suppose we have a list of likely phase labels for a link. A station cannot simply read all the bits without destroying the entanglement. Instead the two stations spend one pair to read a parity, then choose the next parity based on the answer. Only the phase labels on the list have to become distinguishable.

## One question costs one pair

For a nonzero binary row $`a`$, choose an invertible binary matrix $`A`$ whose first row is $`a`$. On their respective halves the two stations implement the **same** basis permutation

```math
|z\rangle\longmapsto |A^{-T}z\rangle .
```

In the [phase-state formula](model.md#supply-and-allowed-operations) change variables to $`w=A^{-T}z`$. Then $`x\cdot z=(Ax)\cdot w`$, so the state becomes $`|\phi_{Ax}\rangle`$. Its first pair has phase bit $`a\cdot x`$. Each station measures that pair in the Pauli $`X`$ basis. Their outcomes agree for phase zero and disagree for phase one. Exchanging the two outcome bits gives the answer at both stations.

Discard the first pair. The rest are still phase-labelled Bell pairs. The remaining coordinates of $`Ax`$ distinguish the candidates on either fixed-answer branch because $`A`$ is invertible. Keep the candidates with that answer and replace their labels by those remaining coordinates. For example, taking the first new bit to be $`x_1+x_2`$ and keeping $`x_2`$ distinguishes the two candidates $`00,11`$ within the even branch as well as $`01,10`$ within the odd branch.

Repeat using the [parity lemma](parity.md). At a singleton, apply the indicated $`Z`$ corrections on one side and discard any surplus pairs. On an empty branch keep the specified number of pairs and use arbitrary corrections. Inputs outside the list can also mimic a singleton. All trials return the same output size, and the branch length never exceeds the chosen budget. No success flag is needed.

## Combining links

For lists of sizes $`s_i`$ corrected in at most $`d_i`$ checks, keep $`k'=\min_i(n_i-d_i)`$ pairs per link. Intermediate stations measure the matching halves on their two sides in the Bell basis and communicate the outcomes. Swapping teleports one half of each pair through the next link. After the usual Pauli corrections the residual phase labels add modulo two, up to irrelevant global phases. This follows from commuting the residual $`Z`$ through a teleportation correction, which can only change its sign.

If all labels are on their respective lists, every retained pair is perfect. Independence of the input blocks gives

```math
F_{k'}\ge \prod_i G_i(s_i).
```

This lower bound can be strict because wrong residual labels may cancel. For example, the [two-link calculation](../verification/README.md#from-a-cut-to-a-list) gives probability 0.960351 of two list hits and actual two-pair overlap 0.964384.

## Proof of the finite-chain theorem

Assume a general protocol has joint overlap at least $`f`$ on $`k`$ pairs, or that its supremum reaches this value. Set $`M_i=2^{n_i-k}`$. By the [list converse](converse.md), the lists of most likely labels of sizes

```math
s_i=\min\{2^{n_i},\lceil M_i/f\rceil\}
```

suffice if we can correct them. Choose the output loss $`b=1`$ when $`f\ge 9/10`$, and $`b=2`$ for $`1/2\le f\lt 9/10`$. If $`k\le b`$, return the empty output. Otherwise give link $`i`$ the budget

```math
d_i=n_i-k+b.
```

The inequality $`M_i\ge f`$ implies $`k\le n_i`$ in the first case and $`k\le n_i+1`$ in the second. Hence $`1\le d_i\le n_i`$ even at the half-overlap boundary.

* With one pair of loss, $`s_i\le\lceil 10 M_i/9\rceil`$ and $`2^{d_i}=2M_i`$.
* With two pairs of loss, $`s_i\le 2M_i`$ and $`2^{d_i}=4M_i`$. Here $`2M_i`$ is an integer even if $`k=n_i+1`$.

In both cases $`s_i\le\lceil 5\cdot2^{d_i}/9\rceil`$. The parity lemma and the physical steps above deliver $`k-b`$ pairs at overlap at least $`f`$. Since the general class includes separate processing, this proves both sides of the [theorem](model.md#finite-chain-theorem).

There is also a direct design rule. To produce $`k'\le\min_i n_i-1`$ pairs, take $`d_i=n_i-k'`$ and correct at least the top $`2^{d_i-1}`$ labels on each link. This gives the lower bound used in the [distance analysis](distance.md).

## What the guarantee costs

A parity needs no generic linear circuit synthesis. Choose a pivot bit in its support, permute it to the first position and add the other selected bits into it. The inverse transpose uses the reversed control directions and the appropriate permutation. Thus each side uses at most a linear number of CNOTs and swaps per query. For a link of $`n`$ pairs and budget $`d`$, the protocol uses at most $`d`$ measurement rounds, $`2d`$ exchanged outcome bits and $`O(nd)`$ local two-qubit gates per side. The two sides can fix all tie-breaking conventions beforehand. Each intermediate station also performs $`k'`$ Bell measurements and produces $`2k'`$ classical bits of swapping data. Link processing may run in parallel. These counts exclude classical computation, forwarding delays and storage time.

The list and the next parity can be found by exhaustive search for explicitly given probabilities. That computation can be exponential in the number of pairs. The protocol measures quantum resource consumption with ideal local control. It gives no efficient classical decoding guarantee.

## Why the noise assumptions matter

Take two one-pair links with the **same** fair phase bit. Each link separately is a separable mixture, but swapping the two cancels the shared error perfectly. Replacing the joint input by a product of the two marginals destroys this effect. The example shows why the proof requires independent links. It does not establish a gap between the two protocol classes with correlated noise.

A second restriction is that errors change only phase. The measurement removes one coordinate while preserving all remaining phase labels. With both bit and phase errors a check can propagate an unobserved error to the surviving pairs. The present decision tree then needs a new justification. See [related work](../references/RELATED_WORK.md) for general Pauli-list purification.
