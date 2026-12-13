# Does a finer grid work at a fixed total duration?

Local exploratory follow-up, frozen before scoring this family. We already know the 6–12-slot equal-ending search failed under slow delivery and that the long answer suffices under the original rule. Could a longer session look like an advantage from finer resolution? Use the same two ways of answering, E stronger opening and W weaker finish, as the [recovery plan](../recovery/PLAN.md). The new test compares the same matched pair with equal total duration and with equal time per step. It is an extension of that timing model. It does not add independent biological evidence.

## Finite design

Use n = 15, 18, 21. Begin at the middle level, end with a flat middle level during the entire last third. Arrange k lows, k highs and the remaining middle levels in the open 2n/3−1 positions, k from 1 to n/3−1. For each (n,k), sort by number of changes, total variation and then the level sequence lexicographically. Within each group with both statistics equal, compare every unordered pair in lexicographic order of indices. Keep even tied openings as negative checks. Prior count of eligible settings is 633,101,285. Reserve 1,152,093,594 onwards. Publish only after prior series and this series pass verification.

## Time model

Use the same likelihood, scoring, two balanced orders, two rules, two dependence conditions and 1,600 cases per stratum as in the recovery study. Generate 102,400 pseudorandom pairs of answers per setting with separate counters. The likelihoods of both response patterns are assumed known under direct readings, with dependence hidden. Use equal prior weights, abstain for half credit on ties, test spherical and ordinary actions on identical probabilities and report short and long answers alone. Settings describe relative time and normalized offsets with equal volume and nominal level histograms within a pair. No absolute concentrations or human exposures are specified.

Use the causal recurrence in the prior plan. With fixed overall duration each slot lasts 12/n of an original 12-slot step. A lag of a full original step is n/12 slots. Linearly interpolate the readings immediately on either side of the fractional delayed time at slot endpoints using zero before onset. Compute the two sums via linear filter weights. Round each impulse weight for each sum to multiples of 2^−24 before multiplying by level differences, then round each evidence threshold as before. No extrapolation beyond the tasting window. The sensor integral in the last third can differ even when the planned last levels agree.

1. Direct, no lag. Use this distribution to lock classifiers.
2. Fixed duration, retention (1/2)^(12/n), no lag.
3. Fixed duration, retention (1/2)^(12/n), lag n/12.
4. Fixed duration, retention (3/4)^(12/n), lag n/12.
5. Extended duration, one original step per slot, retention 3/4 and lag one slot. Same signals programmed over n/12 times the original duration. The comparison to 4 tests the consequence of stretching the signal in this filter model.
6. Direct, response gain instead of biological recovery. The observable probabilities match 1 exactly.
7. Exchange hidden rule labels in 1. All observable mixtures are unchanged.
8. Null from the recovery plan. Exact chance required.

Primary pass requires ≥55% joint balanced accuracy and ≥50% coverage in each of 1–4, plus at least chance in 5. Count passes with at least one point improvement on long alone in 1–4. Flag explicitly whether 5 on its own meets 55% and 50% coverage. Count how many meet these thresholds only in 5 versus 4, and how many in both or neither. Keep 5 separate from robustness across 1–4. Recheck by sampling and separate dependence types. Report rank by worst across 1–4 with lower variation and smaller ID breaking ties. A success requires measurement of delivered profiles before any human interpretation. A failure means this specific family and filter are inadequate. Test histogram, rank, scalar draws, independent NumPy replay, null and mirror as in recovery. Investigate pooled sampled null error above 0.1 percentage point. No optimization against real participant labels.
