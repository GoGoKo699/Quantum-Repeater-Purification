# What can joint processing across a chain add?

Purifying each link and then swapping entanglement is an established repeater strategy. How many extra Bell pairs can the endpoints gain if all stations may coordinate arbitrary local operations through classical communication? We fix the input blocks and the required overlap with the target state of the **whole output register**.

In the [phase-error model](../science/model.md), a target overlap of 50% or higher limits the advantage to **two pairs**. At 90% or higher, the bound drops to **one pair**. Both bounds apply once at the endpoints, regardless of chain length. They require independent links but allow any known distribution of phase flips within each block.

## From one link to a chain

[Pirandola, Theorem 7 and Eq. (70)](https://arxiv.org/pdf/1601.00966#page=12) proves that for a fixed chain of distillable channels, the smallest two-way link capacity gives the asymptotic end-to-end capacity. Distilling the individual links and swapping achieves it. The [dephasing formula, Table I and Eq. (34)](https://arxiv.org/pdf/1905.12674#page=6) shows how the largest link entropy controls the rate for equal local dimensions. The capacity limit takes the number of uses to infinity with the chain fixed. It leaves open the size of a finite loss as more links are added.

[Renes, §6.1, Eqs. (59)–(62)](https://arxiv.org/pdf/1504.05376#page=9) compares a qubit dephasing channel with complete dephasing in a finite-block converse. The resulting test is a classical binary symmetric channel test. [Tomamichel, Berta and Renes, Result 1 and §V.B](https://arxiv.org/pdf/1504.04617#page=4) give a fixed-error expansion through the logarithmic term for a single memoryless dephasing channel. Applying a single-link bound to each cut separately leaves the bound unchanged if one repeats an identical link a million times.

Here we write each link distribution as a mixture of uniform distributions on lists of its most probable errors. For each realization of the hidden list sizes, the proof can choose a different cut through the chain. The protocol never sees these sizes. Independence then converts the expected cut bound into a product of probabilities for **fixed** local lists at the original overlap threshold. That step accounts for accumulated error even when a joint protocol could correlate its decisions across the chain.

## What a pair spent on a parity check buys

[Bennett, DiVincenzo, Smolin and Wootters, §3.2.3 and Fig. 10](https://arxiv.org/pdf/quant-ph/9604024#page=34) explain how bilateral operations and measurement of a sacrificed pair reveal a parity of Bell labels. Their one-way hashing protocol uses random checks to obtain an asymptotic yield for Bell-diagonal inputs.

[Ambainis and Gottesman, Theorem 2, Eq. (7)](https://arxiv.org/pdf/quant-ph/0310097#page=7) allow two-way communication and a prescribed set of Pauli errors. They adapt stabilizer checks to earlier outcomes and guarantee a loss of at most the base-two logarithm of the list size plus two pairs. Their Eqs. (14)–(17) also give the ordinary list-size recurrence used here. The sharper splits below use extra structure of binary phase errors.

The [binary parity lemma](../science/parity.md) exploits the restriction to phase labels. At every positive depth the lemma guarantees a list size of at least five ninths of the number of possible answer strings, rounded up. For ten checks, that gives 569 errors, and the direct calculation at that depth covers 627. This lets [separate purification](../science/purification.md) meet the one-pair guarantee at 90% overlap. The construction bounds the number of checks on the longest branch. Finding the checks can require exponential classical computation.

## What changes with distance

[Zwerger and colleagues, Eq. (1)](https://arxiv.org/pdf/1705.02174#page=3) already multiply segment success bounds to control the global private fidelity of an entire output block in a hashing repeater. [Shi, Patil and Guha, Eq. (7) and Fig. 3](https://arxiv.org/pdf/2502.11174#page=4) study measurement-based repeaters using stabilizer codes. They analyze code-size scaling below threshold and simulate hypergraph-product codes. Both works address what specific repeater designs can achieve. A bound on their performance alone leaves open how much a general protocol can gain.

[Masajada, Philip and Streltsov, Theorem 5 and discussion, pp. 4–5](https://arxiv.org/pdf/2605.23443#page=4) show that maintaining nonvanishing entanglement of formation requires at least logarithmically many channel uses per segment for specified noise classes, including channels with an entanglement-breaking component. Their homogeneous sequential model alternates local operations and classical communication with parallel channel uses. They distinguish this resource model from separately generated link entanglement with two-way purification and swapping.

The [distance result](../science/distance.md) concerns the number of Bell pairs obtainable from a fixed supply on each link. For independent, identically distributed phase flips, the quantile of the largest link error count determines that number to within a bounded additive error. The same analysis constrains arbitrary joint protocols even when chain length grows exponentially with block size. The result assumes ideal local processing and makes no claim about transmission time or fault tolerance.

## Background and sources

In [*Quantum Computation and Quantum Information*, 10th Anniversary Edition](https://doi.org/10.1017/CBO9780511976667), Nielsen and Chuang introduce Bell states and teleportation in §§1.3.6–1.3.7, a phase-flip code in §10.1.2, and stabilizer operations and measurements in §§10.5.1–10.5.3. The [publisher’s contents](https://assets.cambridge.org/97811070/02173/frontmatter/9781107002173_frontmatter.pdf) give the page numbers.

For the papers, section and equation numbers refer to the arXiv versions listed in the bibliography. The comparison concerns these specific results. It makes no priority claim for the parity lemma in isolation.

[Structured bibliography](references.bib) · [Project overview](../README.md)
