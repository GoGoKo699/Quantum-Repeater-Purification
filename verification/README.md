# Reproducing the finite checks

From the repository root, use Python 3.10 or later with the standard library and assertions enabled.

```sh
python3 verification/run_all.py
```

The [runner](run_all.py) prints JSON and exits successfully only if its assertions pass and the results match [expected.json](expected.json). It reads no external data. All pass criteria for the mathematical inequalities use integers or rational numbers. Decimals in the distance examples are rounded for display.

## The six exceptional splits

The [parity lemma](../science/parity.md) uses six polynomial certificates. The runner expands the coefficients at **every** failing split, including both sides of the midpoint. The minimum scores at list sizes 8, 15, 27, 91, 171 and 627 are respectively 1, 7, 4, 4, 12 and 24. All are positive. At each ordinary step through depth 16 it checks both the size condition and maximality under that rule. The depth-16 list has 36,943 entries. The rational lower bound after the geometric tail exceeds five ninths.

## From a cut to a list

The runner enumerates all 15 sorted probability vectors on four strings with probabilities in eighths. It reconstructs each distribution from its uniform prefixes. For every ordered pair of laws it then enumerates the two hidden ranks independently, using a target of two output pairs and overlap thresholds of one half, two thirds, nine tenths and one. Of the 900 tests, 70 meet the cut condition. In all 70, the product of fractional list masses is at least the cut bound.

A second example uses two unequal blocks. The left block has five pairs and its phase labels 0, 1, 2, 4 and 8 have respective weights 300, 250, 240, 165 and 18. The right block has four pairs and labels 0, 3 and 5 have weights 550, 418 and 19. Each other label has weight one. Each block totals 1,000. Integers label binary strings with the least significant bit first.

| Quantity | Value |
| --- | ---: |
| Upper bound on three-pair overlap | 0.925214 |
| Fractional list product at a 90% target | 0.936250 |
| Probability both labels are on their rounded lists | 0.960351 |
| Actual two-pair overlap after swapping | 0.964384 |

The upper bound alone does not certify that three pairs are attainable. The two-pair protocol uses lists of five and three labels. For every raw phase label, the runner evaluates the signed amplitudes under bilateral CNOTs and all four local X readouts at each step. The two readouts compatible with each syndrome have equal probabilities and the same residual state, so the recursion combines them. The left block uses three different sequences of queries.

The runner then checks every middle-station Bell outcome for every residual phase pair and combines the residual distributions. The overlap exceeds the product of list masses because off-list inputs can also give a correct output. Every trial contributes. See [the physical protocol](../science/purification.md).

## Distance at a fixed supply

For the [distance examples](../science/distance.md), a weight class consists of equally likely strings. Filling each class in turn gives the exact probability outside a list without generating all the strings. With 256 pairs per link and independent phase flips of probability one tenth, the runner obtains the following intervals at 99% joint overlap.

| Links | Attainable pairs | Upper bound |
| ---: | ---: | ---: |
| 1 | 106 | 107 |
| 1,000,000 | 64 | 65 |

At 90% joint overlap and the same supply, the runner also checks the final pair. For the integer part of `(5/3)^256` links, the union bound on a majority-decoding error is below 0.056 even when every tie counts as a failure. The list converse excludes two output pairs. With `2^256` links the same converse excludes even one pair. These are mathematical examples with ideal local processing.

The checks cover finite arithmetic, specific physical operations and selected input laws. The proofs in [the scientific account](../science/model.md) establish the statements for arbitrary allowed protocols and growing chains.
