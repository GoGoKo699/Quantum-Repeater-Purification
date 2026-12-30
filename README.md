# Quantum repeater purification

How many more Bell pairs could a repeater chain deliver if every station coordinated its operations across the network?

**At 90% joint fidelity or higher, at most one extra pair.** This holds for any finite chain of independent links with phase-flip noise. The comparison is with purifying the links separately and then swapping entanglement. The bound counts the loss once for the entire chain.

## A million links

Give every link 256 Bell pairs. Each pair has an independent 10% chance of a phase flip. Require 99% fidelity with the entire output register, counting all trials.

| Links | Pairs delivered by separate purification | Upper bound for any protocol |
| ---: | ---: | ---: |
| 1 | 106 | 107 |
| 1,000,000 | 64 | 65 |

The [calculation](science/distance.md#finite-chain) shows two different effects. Distance substantially reduces the yield. Coordinating all the stations can recover at most one more pair in either example.

## The finite guarantee

A general protocol can use any local operations and two-way classical communication (LOCC), including joint processing of the two blocks held by a repeater. Let $`K_f`$ be its best output count at joint Bell overlap $`f`$, and $`K_f^{\rm sep}`$ the best count with separate link processing followed by swapping.

```math
0\le K_f-K_f^{\rm sep}\le
\begin{cases}
2,&1/2\le f\lt 9/10,\\
1,&9/10\le f\le1.
\end{cases}
```

The number of pairs and the known phase-error distribution can vary by link. Errors **within** a link can be arbitrarily correlated. The links are independent. The model assumes ideal local processing and storage, no additional shared entanglement and no postselection. The bounds need not be sharp. They concern the number of pairs, with no guarantee of efficient classical decoding.

## Why a local strategy works

On each link the stations list the most probable phase errors. They spend a pair to learn a parity of the error string, use the answer to select the next parity and correct the surviving pairs. Bell measurements then connect the outputs.

The hard part is proving that short enough lists work simultaneously across the chain. A single cut through a fixed link misses the accumulation of error. Decomposing each link into random uniform lists lets the proof choose a different cut for each realization. The resulting bound guarantees fixed local lists at the original fidelity threshold.

## What if the links also lose pairs?

A missing pair and a phase error can jointly make a link fail even when neither type of fluctuation would suffice by itself. For exponentially many links the exact positive-yield distance exponent is $`-\ln(1-\eta+2\eta\sqrt{p(1-p)})`$, with survival $`\eta`$ and conditional phase-flip probability $`p`$. [Proof and example](science/outages.md)

## Reading routes

* [Model and theorem](science/model.md) → [network converse](science/converse.md) → [parity queries](science/parity.md) → [physical protocol](science/purification.md).
* [Distance and reliability](science/distance.md) gives the rate when chain length grows exponentially with block size and determines when exactly one pair survives.
* [Textbook bridge](learning/SOURCE_BRIDGE.md) and [30 milestones](learning/MILESTONES.md) build the argument from Bell measurements.
* [Related work](references/RELATED_WORK.md) and [bibliography](references/references.bib) identify the inherited ingredients. [Reading guide](llms.txt) maps questions to the proofs.

## Reproduce the examples

Run from the repository root with Python 3.10 or later and the standard library.

```sh
python3 verification/run_all.py
```

The [finite checks](verification/README.md) include the two distance bounds, six parity certificates, and a calculation of the quantum states through measurement and swapping. The general guarantees rely on the analytical proofs.

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
