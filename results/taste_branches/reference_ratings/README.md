# How much does one more saltiness rating tell us?

**Phases 55,201–55,202 · December 10, 2026**

Across 68 people, averaging three earlier saltiness ratings predicted a fourth more accurately than averaging two. Two identical ratings also left room for substantial disagreement. In 26 of the 58 cases with a matching first pair, the larger of the first and fourth ratings was at least 1.25 times the smaller.

We used the four water-reference series in sheet “3.1 Salty sensitive group,” eight dose labels D1–D8 and ID labels A1–A68. One missing value in the third series left 543 of 544 person–dose combinations available for both phases. The target was the fourth recorded rating at the same dose for the same person. [Lu-Lu Zhang, original data, version 1](https://doi.org/10.17632/b8w4vwgdnn.1) · [Frozen questions](../../../reproducibility/repeats_and_shells/PROTOCOL.md)

## 55,201 · Does averaging earlier ratings reduce error on the fourth?

Phase 50,200 found that a person's reports could change on a repeated recipe in a different panel. Here we asked how accurately earlier numeric ratings predict a fourth. For each person, we averaged the squared prediction errors across their available doses. We then weighted each person equally. Lower error means a closer prediction on the supplied log-intensity scale.

| Dose labels | Complete person–dose combinations | First rating | Mean of first two | Mean of first three |
| --- | ---: | ---: | ---: | ---: |
| D1–D2 | 136 | 0.42044 | 0.35219 | 0.31992 |
| D3–D4 | 136 | 0.21966 | 0.18750 | 0.16967 |
| D5–D6 | 135 | 0.15989 | 0.11550 | 0.10457 |
| D7–D8 | 136 | 0.08436 | 0.08291 | 0.07812 |
| All doses | 543 | 0.22149 | 0.18417 | 0.16759 |

Adding the third rating reduced mean squared error by 0.01658 squared log units, about 9% of the two-rating error. The approximate 95% paired interval across people was 0.00192 to 0.03124. Each individual dose band's interval crossed zero. The first-to-second gain pooled across doses was 0.03732 (−0.03088 to 0.10552), and the first-to-third gain was 0.05390 (−0.02485 to 0.13265). These intervals quantify variation across people for this particular split. An independently collected panel would test how well the gain carries over.

## 55,202 · When the first two ratings agree, can the fourth still differ?

Phase 55,201 identified complete four-rating records. Restricting those records to matching first and second values opened this branch. The fourth differed in 44 of 58 eligible combinations (75.9%) drawn from 36 people. In 26 of 58 (44.8%), the difference reached a factor of 1.25 on the original scale, equivalent to a change between 20 and 25 in either direction. The factor is a descriptive cutoff. People could qualify at several doses.

| Dose labels | Matching first pair | People | Fourth differed | At least 1.25-fold |
| --- | ---: | ---: | ---: | ---: |
| D1–D2 | 25 | 23 | 18 | 11 |
| D3–D4 | 9 | 9 | 8 | 5 |
| D5–D6 | 12 | 9 | 9 | 4 |
| D7–D8 | 12 | 11 | 9 | 6 |
| All doses | 58 | 36 | 44 | 26 |

## Eight perspectives on each question

| Perspective | 55,201 · Forecasting a fourth rating | 55,202 · Following identical ratings |
| --- | --- | --- |
| Who | Each of 68 panelists counts equally. | 36 panelists contributed matching pairs. |
| What | Compare three ways to predict the same fourth value. | Count any change and changes of at least 1.25-fold. |
| Where | Compare within each dose band and across all eight doses. | Keep each person's dose fixed. |
| Why | Determine how much another reading adds. | Test the assumption behind stopping after agreement. |
| When | Reserve the fourth source-labeled series throughout. | Inspect the fourth only after selecting the first pair. |
| How | Compute paired per-person differences in squared error. | Compare the log ratings using the prespecified tolerance. |
| If | A reproducible gain justifies testing a third reference prospectively. | An empty matching group would leave the rate undefined. |
| Can | Can a different panel reproduce the gain? | Can an early-stopping rule predict a future rating within a chosen tolerance? |

**Pilot implication.** Include a third blinded reference in a calibration pilot and reserve a later rating for scoring. To learn about spacing, assign comparable repeats within a block or across blocks, balance their order and record elapsed time. These archived series do not identify which schedule works better. They also do not measure the origin of a point of view.

The direct UAD sphere chart preserves the one- and three-rating errors in phase 55,201 and the two change rates in phase 55,202. Inversion recovers each pair to within 1e−12 in each dose band and in the pooled data. [Numeric results and coordinates](scores.json) · [Replay and independent verification](../../../reproducibility/repeats_and_shells/README.md)
