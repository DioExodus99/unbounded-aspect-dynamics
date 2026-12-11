# Reproduce the open-question audit

The baseline is UAD commit `3bdb87ca97c6cc07a190d5d60b253597feaf265d`. Run from the repository root with Python 3.12, NumPy, SciPy and MDTraj 1.11.2. The only source inputs are published project files. The new simulations use the archived ion-pair generator equations and original fitting functions. The original 200 reference cases for draws 1–2 have their two outcome flags checked before the independent results are accepted.

~~~sh
export PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1
python reproducibility/question_audit/lifetime.py
python reproducibility/question_audit/lifetime.py --crossed
python reproducibility/question_audit/water.py
python reproducibility/question_audit/audit.py
python reproducibility/question_audit/verify.py
~~~

## What the count includes

Five source tables contain exactly one primary verdict for each integer phase from 19,173 through 32,172. Recount the first series from its decision field and check the archived independent case verifier. For the next four, reconstruct each compound verdict from its four original checks. An eligible failing check gives no, four passes give yes and insufficient support without a failure gives undetermined. Assert the prior-branch links are one-to-one and their question text differs. Other study families keep their own outcome vocabulary. The published phase directory supplies a contiguous coverage map, including original-file gaps.

## Small-sample readout

Every question classed as insufficient or undetermined has both an original verdict and an auxiliary reading of the old data. This audit is retrospective and the auxiliary reading cannot validate the original support criterion. It keeps original clue choices, folds, route, model, comparison signs, and pass/fail checks already supported by the protocol. For missing checks, allow observed nonempty cells below the original minimum. Matching requires half of cases covered where specified. The expanded eligible strata can change a matched estimate. Single-deletion, single-label flip, loss, and pooling rules retain their original purpose. An empty fitted category is never interpreted as a measured forecast. For conjunctive tests one observed failure settles the descriptive conjunction even if other components are undefined.

- For single-rate, joint and reversal questions, use exact empirical fractions. For an empty cell, bound its fraction between zero and one and assess the extreme values of the contrast. The joint contrast is monotone in each cell rate and the reversal product is multilinear. For a resolving clue, look for a nonempty pair of pure opposite children in a mixed parent.
- For marginal overlap, compute the exact joint-count interval width whenever the primary-event denominator exceeds zero. For window ranking, read the stored within-group concordance minus one half. Preserve the original direction and precision threshold. A window with no estimate remains undefined.
- For calibration-routed trees, keep the archived third and fourth clues, calibration direction where available, and add/replace route. Retain the actual validation blocks. A missing calibration direction or a scored category absent from the fit leaves its check unassessed.
- Classify the question as criterion met only when the requisite checks establish the claim. Use criterion not met for an observed contradiction. Use unknown when the comparisons do not determine the result. These flags are descriptions of the given records; they supply no sampling precision or new observed cases.

## Files

[Water sensitivity plan](WATER_PLAN.md) · [Same-design simulation plan](LIFETIME_PLAN.md) · [Crossed-condition plan](CROSSED_PLAN.md) · [Results and review register](../../results/question_audit/README.md). Simulation plans are local pre-computation specifications, not independent preregistrations. The new simulations apply frozen archived cutoffs and use distinct draws for the original, same-design, and expanded datasets. The new same-design calibration must select the comparable branch before its answer is credited. The original questions and all their original decisions remain visible.
