# Spherical DNE · Phases 1354–1453

**Question.** When a clue changes two behavioral readings, can one rotation of the DNE sphere describe their relationship across people and transfer to a second experiment? Joe Lewis's premise is that the equation itself is the answer. A shared rotation is one added restriction on the relation. The basic chart also represents every ordinary planar rule after decoding.

This specification precedes the new fits. We already know the published behavioral results and the Phase 1353 model comparison. These are retrospective transfer and mathematical checks on existing data.

## Readings and numbered units

| Phases | Test cohort | Readings and conditions |
| --- | --- | --- |
| 1354–1371 | Word experiment 2, 18 observer records | Exact identification and position accuracy, unrelated vs related spoken clue |
| 1372–1389 | Word experiment 3, 18 records | Exact identification and letter-case accuracy, same clue contrast |
| 1390–1420 | Bar experiment 2, 31 records | Fraction of responses nearest the target bar in color and tilt, neutral vs switch cue |
| 1421–1451 | Bar experiment 3, 31 records | Same two fractions and neutral vs switch comparison |
| 1452 | Geometric identity and positive controls | Derive the invariant circle for constant second reading, verify decoding of a planar shift, test the estimators on synthetic rigid motions |
| 1453 | Repeatability of the relation | Compare cross-condition geometry change against same-condition split-half variation on all four source files |

For the 98 observer phases, train on every member of the other experiment in the same family. Within one experiment transfer no fitted parameter from its own outcomes. A test observer supplies both baseline readings. Scores compare a forecast with their estimated outcomes under the other cue. Position and case are different questions, so word transfer explicitly crosses that change. Observer identifiers belong to their own files. Both bar features use nearest-item credit including divided credit for ties. Each word duration has equal weight. Use the frozen Phase 1253–1352 summaries and the two teams' original files for the split-half experiment. [Earlier source manifest](../after_display/sources.tsv) · [Original word study](https://doi.org/10.1038/s44271-026-00478-9) · [Original bar study](https://doi.org/10.3389/fpsyg.2024.1433405)

## Competing predictions

Map rate pairs with the Phase 1353 chart, zero origin and scale one for both probabilities. Estimate one proper 3-D rotation with free axis and angle. Compare it with one planar rotation plus translation (three parameters each). Also report a two-axis translation, the unchanged pair, the training cohort's target mean, and a scalar contraction or expansion around training cohort means (three parameters). Fit the rotation and planar rigid transformation on squared errors in decoded rate units. Anchor fit with identity and geometry-based initial estimates. Use unbounded model outputs during fitting, then apply the same probability bounds for held-out scoring and count out-of-range predictions. Repeat sphere fits at scales 0.5 and 2.0 without selecting an axis or scale on the test cohort.

Primary performance is root mean squared error in percentage points with equal observer and feature weights. Show both observed and predicted readings in the individual phase report. Report paired differences in score between the two rigid models with a descriptive 95% bootstrap over target observers, conditional on the fitted source cohort. Show when simpler predictors do better. The primary scale is fixed. Scientific interpretation depends on transfer across experiments and the two families use different outcomes.

## An equation that does not require an endpoint prediction

One shared rigid rotation preserves every pairwise spherical angle. For each cohort, compare observer-to-observer angles in the two conditions at unit scale using the mean absolute change across unique observer pairs. Quantify measurement noise with 256 deterministic random half splits inside observer, condition and duration (word) or probed dimension (bar). Keep equal half sizes inside each cell, randomly omitting one trial when odd. Average the four cross-condition half comparisons and the two within-condition half comparisons per split. Report both and their difference. Split repeats reuse the same trials and observer pairs share people. They do not yield independent replicates or a significance test.

A constant second reading in planar DNE gives Y + bZ = b on the unit-scale sphere. Phase 1452 will test this identity on a grid, compare with a fixed spherical Y, and check whether the competing fitters recover exactly generated data under their own rules. Preserve all outcomes, the observer-level reports, numerical tables and reproduction instructions.
