# Which missing measurements matter?

Suppose we keep a sodium ion’s changing mixture of neighboring water and protein oxygens but lose both counts. On two archived rotary motor simulations, reconstructing every count pair needs 131 extra totals under the model below. Asking only whether any protein oxygen was nearby reduces that minimum to 106. The smaller schedule recovers all 1,000 presence or absence answers while leaving 26 count pairs ambiguous.

Run `python3 -B run.py` here with Python 3.10 or later and ordinary assertions. The standard-library script checks the input digests and generates [questions 21–40](questions.json). Each question includes four checks and a limitation. These are retrospective calculations on existing data. The archived answers are available for validation.

## What was hidden

The [source study](https://doi.org/10.1038/s42003-026-11442-y) simulated a rotary sodium motor. This is a different system from the sodium–potassium pump energy calculation. See [UAD phases 17168–18167](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/main/notes/PUMP_STATE_17168_18167.md) for the choice of checkpoints and the original forecast task. These rows come from just two selected trajectories. Neither actual oxygen identity nor subjective experience is reconstructed here.

- [Checkpoints](../inputs/phases.tsv) contain 349 rows from run 5 and 651 from run 35. W and P count nearby water and protein oxygen atoms. The stored sphere coordinates yield a contact angle x/(1−z) in radians. Its squared sine gives the smoothed fraction q = (W + ½)/(W + P + 1). We use only this angle as the local input. No relation between motor motion and oxygen counts is assumed.
- Recover q within numerical rounding by choosing the nearest fraction of denominator at most 50. The largest sensitivity ceiling tested is W + P ≤ 24, which ensures the true reduced denominator is at most 50. Each recovered fraction agrees with the exact count-derived value within a billionth. For the main analysis, allow all nonnegative integer pairs with total N = W + P ≤ 12. That ceiling is hypothetical. Given q and N, the only possible counts are W = q(N+1) − ½ and P = N − W.
- [Logged interruptions](../inputs/interruptions.tsv) supply a separate inventory for question 39. Each sampling grid uses a common time offset in both runs. A hit means an intersection with an already flagged episode. It need not identify both endpoints.
- [The earlier count schedule](../inputs/schedule.csv) supplies the fixed times to verify for question 33. Its reported totals are checked against the archive. The new search also reproduces its choices without using those totals.

## Assumptions behind the result

Link consecutive retained rows if the change in N is at most three times the elapsed nanoseconds. Each run uses the other run’s maximum rounded-up rate. The training counts and the full angle sequence are already available for this calculation. Sensor costs during acquisition and the costs of estimating that rate are outside the comparison. The rate limits differences between checkpoints and leaves intermediate exchanges unobserved.

For each target, scan pairs of feasible histories. An interval begins when two histories diverge from a common state or start apart. It ends when they can meet at the next sample or reach the end. Count it only if the target differs somewhere inside. Take the first possible ending and query the total there. Restart the search after that position. A separate ordered-pair search verifies that the selected totals rule out all disagreements about the target. It then checks each disjoint interval in turn. Even reading every total outside that interval permits a pair with different answers. Each interval therefore needs at least one query. The guarantees concern a fixed set of times chosen after seeing all fractions but before revealing the target run’s totals. They do not cover arbitrary adaptive readouts.

Question 31 instead settles each timestamp in order and may request only its own total. In that calculation, waiting one retained angle cuts the count from 146 to 136. The observer can resolve some ambiguities by waiting, but may have to keep earlier observations available for later retrieval.

## The 106 fixed queries for protein presence

The times below are nanoseconds in each run’s own clock. They are generated as the set B in [the script](run.py).

**Run 5**  
172, 196, 197, 198, 221, 223, 231, 266, 268, 281, 284, 289, 293, 295, 297, 300, 303, 310, 314, 320, 327, 331, 333

**Run 35**  
293, 294, 295, 304, 306, 322, 332, 334, 337, 341, 346, 348, 351, 358, 365, 378, 379, 393, 403, 404, 407, 416, 417, 419, 422, 430, 434, 443, 447, 449, 452, 460, 462, 465, 467, 469, 480, 482, 483, 487, 496, 497, 506, 511, 521, 530, 534, 536, 539, 542, 546, 551, 553, 557, 562, 563, 571, 574, 577, 581, 586, 590, 597, 599, 607, 614, 653, 680, 684, 688, 695, 697, 702, 705, 714, 721, 726, 730, 732, 734, 736, 740, 752

The physical meaning of a recovered flag is narrow. It tells us whether at least one protein oxygen lay within the distance threshold at a stored time. The same counts can come from different atoms and do not establish transport across a membrane.

## Independent verification

[The second algorithm](check_schedule.py) starts from the archived fractions, prunes candidate totals in both directions, then finds the shortest sequence of anchors with no unresolved target between consecutive anchors. An anchor supplies a total count. The calculation considers all compatible endpoint values before revealing the archived ones. It uses the same cap and rate. This verifies the algorithm on the same two trajectories and does not supply an independent biological sample.

[The recorded output](independent.txt) gives the minima separately for run 5 and run 35. There are many optimal fixed schedules. The interval calculation for the realized archive gives 10 and 16 unresolved exact pairs across all optimal presence schedules, even when ties are broken differently. These residual counts concern the stored data, while the guarantee for presence covers every allowed history for these fractions and times.
