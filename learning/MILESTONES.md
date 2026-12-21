# From one Bell pair to a chain of repeaters

The first ten milestones build the physical comparison from one noisy pair. The next twenty follow two arguments that meet at the same fidelity threshold, then ask how the answer changes with distance.

Section numbers refer to Nielsen and Chuang, [*Quantum Computation and Quantum Information*, 10th Anniversary Edition](../references/RELATED_WORK.md#background-and-sources). The [source bridge](SOURCE_BRIDGE.md) connects the textbook to this project. The linked proofs supply the chain results.

## Phase 1 · Background and preliminaries

### M01 · What makes a Bell pair useful?

Start with no earlier dependencies. Compare the two possible relative signs in a Bell pair. Both give identical results in the computational basis, yet their correlations in the X basis differ. This is the error the chain must repair.

§1.3.6 · [Pair states](../science/model.md#supply-and-allowed-operations)

### M02 · How can a string describe a noisy block?

Use M01 to connect each one in a binary string to a local phase flip. The string specifies the signs of all the pairs and gives a concrete meaning to a candidate error.

§10.1.2 · [Phase labels](../science/model.md#supply-and-allowed-operations)

### M03 · What information reaches a station?

Use M02 to distinguish knowing the probabilities of the strings from knowing which string occurred. Even a block whose flips all share one random bit can be independent of the next link.

[Block mixtures and independence](../science/model.md#supply-and-allowed-operations)

### M04 · Why ask about several phase bits together?

Use M01 and M02 to interpret a parity as the answer to an even-or-odd question. A single check can separate several candidates while leaving other pairs available for use.

§§10.5.1–10.5.3 · [A four-string example](../science/parity.md)

### M05 · What does a measurement cost?

Use M04 to trace the two local X measurements and the exchange of their outcomes. The stations learn one answer and lose the measured pair. This turns the depth of a decision tree into a physical cost.

§10.5.3 · [One question costs one pair](../science/purification.md#one-question-costs-one-pair)

### M06 · How does teleportation move entanglement?

Use M01 to follow a teleportation in which the input is half of a Bell pair. A Bell measurement and a reported correction leave a pair between the outer stations.

§1.3.7 · [Swapping as teleportation](../science/purification.md#combining-links)

### M07 · Where do errors go after a swap?

Use M02 and M06 to track a residual phase flip through a Pauli correction. Two wrong signs can cancel. This explains why correcting every link is sufficient for a perfect output on a trial.

[Residual labels](../science/purification.md#combining-links)

### M08 · How much freedom does a repeater have?

Use M03, M05 and M06 to compare separate purification followed by swapping with general local operations and classical communication. In the latter class a station can process both adjacent blocks together and react to distant messages.

[Allowed operations](../science/model.md#supply-and-allowed-operations)

### M09 · What counts as a good delivery?

Use M07 and M08 to distinguish whole-register Bell overlap from average quality per pair. All trials count, and one wrong label can make the whole register orthogonal to the target.

[Endpoint score](../science/model.md#supply-and-allowed-operations)

### M10 · What does a fixed-chain capacity leave open?

Use M08 and M09 to frame the comparison at the same supply and overlap. A rate obtained by taking ever larger blocks on a fixed chain leaves room for losses that grow with the number of links.

[Earlier capacity results](../references/RELATED_WORK.md#from-one-link-to-a-chain) · [Finite-chain question](../science/model.md#finite-chain-theorem)

## Phase 2 · Narrative and innovation

### M11 · How can a random list reproduce one link?

Use M03 to reconstruct the four-label example by mixing a singleton and a uniform list of three. This gives a way to analyze the input without supplying the stations with extra information.

[Random list representation](../science/converse.md#a-random-list-for-each-link)

### M12 · Why compare a link with completely random phases?

Use M01 and M11 to see how averaging every possible sign cancels the coherences. The resulting separable state provides a reference against which a shorter uniform list can be bounded.

[Complete dephasing](../science/converse.md#a-cut-for-each-realization)

### M13 · Which cut constrains a coordinated protocol?

Use M08, M09 and M12 to bound the same conditional output at each cut. Taking the smallest bound before averaging allows the limiting link to change from one list realization to the next.

[Conditional cut bound](../science/converse.md#a-cut-for-each-realization)

### M14 · How does independence enter the bound?

Use M03 and M13 to express the probability that every conditional bound exceeds a given level as a product. Integrating these probabilities recovers the average minimum even when the protocol coordinates its actions.

[Survival probabilities](../science/converse.md#preserving-the-fidelity-threshold)

### M15 · Can the stations use fixed lists at the original threshold?

Use M11 and M14 to follow how a chord bound, Jensen's inequality and the logarithmic mean compare the average minimum with a product of list masses. Rounding list lengths up now gives a concrete target for each decoder.

[Threshold proof](../science/converse.md#preserving-the-fidelity-threshold) · [List guarantee](../science/converse.md)

### M16 · Can a parity always split a difficult list?

Use M04 and M15 to relate the imbalance of a split to the size of its larger child. Averaging the squared imbalance over all parities guarantees a useful question on every branch.

[Ordinary splitting rule](../science/parity.md#splitting-a-list)

### M17 · Why do six small improvements matter?

Use M16 to see why counting subsets with zero XOR guarantees that at least one parity splits the list well enough. Six sharper steps leave enough room for the later losses in the recursion.

[Polynomial tests](../science/parity.md#six-sharper-splits)

### M18 · How large a list fits a fixed number of questions?

Use M16 and M17 to compare guaranteed list size with the number of answer strings. Bounding the remaining loss by a geometric series keeps the fraction above five ninths at every depth.

[Uniform depth guarantee](../science/parity.md#keeping-the-fraction-above-five-ninths)

### M19 · How does the next question become a physical operation?

Use M05 and M18 to follow a reversible change of basis on both sides. It places the requested parity on the pair to be measured and keeps the surviving candidates distinguishable within each answer branch.

§§10.5.1–10.5.3 · [Bilateral operation](../science/purification.md#one-question-costs-one-pair)

### M20 · What happens when a label misses its list?

Use M07, M09 and M19 to explain why the protocol always returns the prescribed number of pairs. Multiplying the list probabilities gives a lower bound on overlap because residual errors can still cancel.

[All branches](../science/purification.md#one-question-costs-one-pair) · [Two-link example](../science/purification.md#combining-links)

### M21 · Why is the loss counted only once?

Use M10, M15, M18 and M20 to match every local list to a check budget leaving the same output size. At least 90% overlap costs at most one extra pair across the chain. From 50% to just below 90%, the two-pair bound suffices.

[Budget comparison](../science/purification.md#proof-of-the-finite-chain-theorem)

### M22 · Which resources could still be expensive?

Use M19 and M21 to separate the local gates, exchanged bits and measurement rounds from the classical work of finding a list and its queries. The pair guarantee allows exponential search and ideal storage.

[Resource accounting](../science/purification.md#what-the-guarantee-costs)

### M23 · What would shared noise change?

Use M03, M07 and M14 to explain why two links carrying the same fair sign can swap perfectly despite separable marginals. This exposes the role of independent inputs. Bit flips pose a different problem for the surviving labels.

[Noise boundaries](../science/purification.md#why-the-noise-assumptions-matter)

### M24 · Which error count sets the scale of a long chain?

Use M15 and M20 for independent flips with the same probability below one half. Sorting by the number of flips turns simultaneous list coverage into a quantile of the largest error count across the links.

[Hamming balls and partial shells](../science/distance.md#finite-chain)

### M25 · How many pairs remain after a million links?

Use M21 and M24 to compare 256 pairs per link at a 10% flip probability and 99% target overlap. The guaranteed and excluded list sizes narrow the optimum to 106–107 pairs on one link and 64–65 on a million.

[Finite bounds and example](../science/distance.md#finite-chain)

### M26 · When does increasing distance reduce the rate?

Use M24 and M25 to connect the probability of a rare error count with the number of strings it covers. Competing exponential scales determine the output fraction when the chain grows with block size.

[Rate and critical exponent](../science/distance.md#from-the-quantile-to-a-rate)

### M27 · Why do finite blocks behave differently in short and long chains?

Use M26 to compare a normal quantile at fixed length with a rare tail at exponential length below the critical exponent. The first produces a square-root correction in general, while the second shifts the count logarithmically.

[Two limiting regimes](../science/distance.md#corrections-at-finite-block-size)

### M28 · What if the output rate is fixed first?

Use M20 and M26 to reverse the question. At a prescribed positive rate below single-link capacity, the order of the overlap loss initially grows linearly with length. The estimate includes a polynomial factor as well as an exponential one.

[Reliability bounds](../science/distance.md#reliability-at-a-prescribed-output-rate)

### M29 · Can one pair survive at zero rate?

Use M19, M24 and M26 to see how relative parities leave just two complementary strings. Fix an overlap strictly between 50% and 100%. At the specified critical length, choosing the lighter string saves exactly one pair for large blocks. Above the critical exponent even one becomes impossible.

[The final pair](../science/distance.md#the-final-pair)

### M30 · What can coordination buy, and what does distance still cost?

Combine M21–M23 and M25–M29 to distinguish two effects. The extra yield from coordinating repeaters stays bounded for independent phase-error blocks at overlap of at least 50%. The yield itself can fall from a positive fraction to a single pair or zero. The bounds leave open whether either coordination advantage is attained.

[Finite-chain theorem](../science/model.md#finite-chain-theorem) · [Distance comparison](../references/RELATED_WORK.md#what-changes-with-distance) · [Project overview](../README.md)
