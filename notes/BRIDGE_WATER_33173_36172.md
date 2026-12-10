# Does the water between sodium and chloride leave sooner?

**Phases 33,173–36,172 · December 10, 2026.** In four new simulations at 2.994 mol/kg NaCl, the water initially shared by a sodium and chloride had a 27.72% chance of being outside sodium’s shell 10 picoseconds later. Other waters around the same sodium had a 28.43% chance. Only one of the four runs favored the predicted faster loss of shared water. Matching waters more closely on their starting distance changed the sign of the average, and the runs still disagreed. These data leave the direction unresolved.

[Design fixed before scoring](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/b774bc4d66cf56b9e2d48f0565d699d97730bd93) · [All 3,000 phase records](../results/bridge_water/README.md) · [Code and replay](../reproducibility/bridge_water/README.md)

## What was measured

Each new periodic box contained 13 NaCl pairs and 241 water molecules with persistent identities. Temperature and pressure targets were 298.15 K and 1 bar. After 60 ps of warm-up, each simulation produced 401 snapshots over 100 ps. For the primary question, the nearest chloride started 0.40–0.60 nm from sodium. A shared water’s oxygen started within 0.32 nm of sodium and 0.36 nm of that chloride. The comparison waters were in the same sodium shell, outside that chloride radius. We compared the two fractions at each eligible starting ion and time and gave each of the four runs equal weight in the overall estimate.

| New seed | Eligible sodium–time pairs | Shared water outside at 10 ps | Other water outside at 10 ps | Difference, percentage points |
|---:|---:|---:|---:|---:|
| 33173 | 614 | 31.87% | 32.02% | −0.15 |
| 33923 | 761 | 25.45% | 25.80% | −0.35 |
| 34673 | 553 | 29.48% | 28.89% | +0.58 |
| 35423 | 537 | 24.08% | 26.99% | −2.91 |
| Equal-run average | 2,465 total | **27.72%** | **28.43%** | **−0.71** |

The underlying count was 3,221 shared-water observations and 11,322 comparison-water observations. Ions, molecules, and overlapping time windows recur. The four simulation starts are the units for judging consistency. An illustrative t interval across the four run differences is −3.13 to +1.71 percentage points. Four short runs provide little information about the tails of the run-to-run distribution. The primary outcome counts endpoint absence. It does not identify the first departure or an uninterrupted residence time. [Eight run-level contrasts](../results/bridge_water/primary.tsv)

Three of four earlier, lower-concentration runs favored the opposite ordering from the new average. At approximately 1.12 mol/kg, their mean difference was +3.85 percentage points (32.30% versus 28.45%). Those boxes also differed in temperature, pressure control, box composition and warm-up. This comparison does not isolate concentration. A discriminating follow-up would use a matched low-concentration arm under the same NPT conditions, a second ion/water force field, longer equilibrations, and enough independent starts to bound a prechosen meaningful difference.

## What changed with the definition?

Matching within 0.01 nm starting Na–O distance bins moved the four-seed mean difference from −0.71 to **+1.83 percentage points**, with two runs on either side of zero. Keeping only origins 10 ps apart gave **−1.37 points**, also split two versus two. These adjustments select different eligible observations. Separate probabilities for shared and comparison waters predicted the primary endpoint slightly worse than a common probability in every held-out run. Using the probability sphere in place of ordinary separate-group pooling improved that comparison in two of four runs.

| Question type | All four favor the stated direction | All four oppose it | Mixed |
|---|---:|---:|---:|
| Shared waters have a higher event fraction | 0 | 183 | 417 |
| That difference persists after starting-distance matching | 0 | 64 | 536 |
| That difference persists with spaced origins | 10 | 68 | 522 |
| Separate-group predictions improve on a common probability | 52 | 99 | 449 |
| Sphere pooling improves on ordinary separate-group pooling | 6 | 10 | 584 |

All 12,000 checks met the protocol’s minimum denominator. Signs include very small differences. The phase count represents related questions across definitions, events, time horizons and estimators. All use the same four production runs. There is no multiplicity-adjusted discovery claim. Prior molecular simulations already described exchange of an intermediate water in an NaCl pair. The present comparison adds specified controls, run-to-run results and replayable coordinates. [Full summary](../results/bridge_water/summary.tsv) · [Earlier quantum-mechanical simulation, especially Fig. 10](https://epub.ub.uni-muenchen.de/22632/1/oa_RSC_22632.pdf) · [Alternative electrolyte force field](https://doi.org/10.1063/1.5121392)

## How Lean connects the UAD equation to the evidence

The primary DNE pair is [0.27719 | 0.28427], using the equal-run average in each position. For each run the tables preserve both frequencies and the three coordinates of their spherical DNE point. Lean verified over the real numbers that both readings can be recovered, the point lies below the north pole, and comparing X and Y preserves their ordering. It also verified the project's constant-reading equation Y + kZ = k exactly when the second reading equals k. Those facts apply even when the empirical direction changes on the next run.

Lean also verified an obstacle to interpreting separate molecular and human datasets. If a binary molecular event and a binary sensory report each occur half the time, their joint frequency can be anything from zero to one half. Perfect agreement and perfect opposition give the same pair of marginal readings, hence the same point on the DNE sphere. A theorem can establish this limit exactly. A same-trial measurement is what would narrow it in a particular experiment. [Twelve checked theorems and replay instructions](../reproducibility/lean/README.md)

## What the human data add

We made a separate, descriptive check of Lu-Lu Zhang’s published taste data. At nominal salt level D4, all 68 people had at least two different log-intensity ratings across four water-control blocks. The median within-person range was 0.545 log units. The data table supplies the blocks and dose labels. It does not establish their temporal order, the cause of the variation, or the hydration state on an individual trial. [Eight nominal dose levels](../results/bridge_water/sensory_controls.tsv) · [Source workbook, version 1](https://doi.org/10.17632/b8w4vwgdnn.1)

A future taste study can interleave a blinded fixed-NaCl reference, standardize the rinse and timing, record the preceding sample, and vary the rest position across sessions. Pair an independently validated physical readout with the same person’s trial-level rating and account for dose, order and prior exposure. Published work has paired lingual surface potential with reported saltiness. Measuring water identity at the receptor would require a different validated observable. A claim about how brain cells generate a point of view would additionally require a design that ties a specified neural mechanism to experience while accounting for attention, sensory discrimination and response ability. None of the four new boxes contains neurons. [Previously proposed paired study](../reproducibility/experience_bridge/PAIRED_STUDY.md) · [Feldman and colleagues](https://doi.org/10.1093/chemse/bjp009)
