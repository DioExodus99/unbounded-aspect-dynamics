# Which part of the sip supplies the answer?

Exploratory plan for UAD phases 90,205–95,204. This document precedes the new scoring. Earlier UAD analyses used these people and the individual period rates are already known. The pump totals and matched-start control of phases 46,195 and 64,705 onward motivated this study. There is no new participant sample. Keep other projects and private correspondence out of the release.

## 90,205–92,704 · Can a later report reconstruct a contrast at the beginning?

Use the [Visalli and Béno archive](https://doi.org/10.17632/3j6h7mrxnf.1), version 1, with the [previous hash, periods and thresholds](../taste_repeats/README.md). Follow the [ten eligible pairs](../taste_redistribution/PROTOCOL.md). For A then B in recipe-code order, define X as B's binary selection minus A's for the beginning, Y as the same difference for a later period. Both take values −1, 0, +1. Zero includes both selected and neither selected. Exclude only a missing required record. Labels are selections, not a ranking of intensity. A panelist never made this reconstructed two-sip choice.

Primary example fixed here: S12 vs S13, any recalled salty selection, finish as the later period. Show the full 3 by 3 table. Compare with the two live panels. First report the fraction of **all** paired people with a difference in both periods but in opposite directions, plus a 95% Wilson interval. Also show how many beginning differences that covers. A match is compatible with several strategies. For this pair the final ten seconds of programmed salt differ by exactly the opposite of the first ten. Other ingredients vary. Early and late sensory reports need not obey that identity.

Ten pairs × five rules (three nested recall cutoffs, two live panels) × five delivered descriptors × two later periods (middle or finish) × five questions. Keep all participants in the following denominators, including ties. Do not select a rule on its performance.

1. Compare the signed panel differences at the beginning and later.
2. Compare the fractions with opposing versus matching nonzero directions.
3. Compare differences confined to the beginning versus confined to the later period.
4. Compare the mean product XY to the mean over all different-person X,Y pairings. This removes the mechanical overlap from the margins under random reassignment excluding self.
5. Predict X as a three-category outcome for each left-out person. Compare the baseline probabilities (category counts plus one each, normalized) against conditional counts at that person's Y shrunk with four baseline observations. Use the sum of squared probability errors over three classes, smaller is better. Repeat the whole calculation deleting each participant in turn. This is retrospective reconstruction, never a prediction made before tasting.

Use the full pair of estimates and low/high bounds on their difference from single-person deletions. Give identical weight to each person. Report limited variation explicitly. No multiple-testing discovery claims.

## 92,705–95,204 · Can an ending supply the same clue?

One pair per program. The first sample has relative concentration 1 + a times the signed excursion, meaning 1 + a·s at bin s, and the other has 1 − a·s. Equal flow and eight equal durations. Each row below has the same multiset, two pluses, two minuses and four zeros. The first two bins are the beginning, the middle four provide compensation, the last two form the finish.

| Program | Start | Middle | Finish |
|---|---|---|---|
| Opposite | 0 + | 0 − + 0 | − 0 |
| Level | 0 + | 0 − + − | 0 0 |
| Together | 0 + | 0 − 0 − | + 0 |
| Same start | 0 0 | 0 − + − | + 0 |

Cross four programs with amplitudes 0.1 to 0.5 by 0.1, persistence r = 0, .2, .4, .6, .8 and scoring offsets −.5, −.25, 0, .25, .5 bins. Filter each difference d by v[t] = r v[t−1] + (1−r)d[t], initially zero, with neutral input after delivery. Integrate the piecewise constant trace over windows [0,2), [2,6), [6,8) translated by the offset. Positive shifts read later. Let E, M, F be these areas. Use a logistic choice function L(x) = 1/(1+exp(−x/0.2)) with arbitrary fixed scale for **integrated** differences. Its probabilities are examples, never fit to participants.

For each of 500 settings compare (1) E vs programmed start area, (2) F vs contribution from bins 7–8 alone, (3) L(E) vs L(−F), (4) L(E) vs L(−M−F), (5) L(E) vs L(E at zero offset). Also recompute each difference at both adjacent quarter-bin offsets as sensitivity checks, extending the grid at the ends. Verify the neutral washout remainder and the full-area identity. The primary worked example is a = .3, r = 0, zero offset. Compare that with r = .6. Count model settings descriptively only. Test whether ending-only separation survives and whether the whole remainder can still encode the beginning. Material differences, equipment tolerances and sensory noise require calibration.

## Branch and evidence rules

Each five-question set starts with the comparable pair. Verified paired records open questions 2 and 3. The complete joint table opens 4 and enough training cases open 5. In a program, equal input and a defined start open the end decomposition, then the two alternative readouts and clock check. A nonzero difference is never required to open a diagnostic. If an input is unavailable, stop before computing that branch. Causal interpretation awaits a blinded manipulation with verified delivery and oral measurements. Answer eight perspectives and keep four numerical checks per phase. Apply the direct UAD stereographic chart to the two unrounded estimates and test recovery and order. Use no sphere-based gain claim for an invertible coordinate change.
