# Phase 133 — Does scalp activity improve report prediction beyond stage and eye activity in a new observer?

Can two scalp features help forecast a new participant’s reports when stage and eye-channel features are already known?

Leave one Zhang observer out. Compare fixed L2 logistic models with stage indicators and eye slow/alpha fractions versus the same model plus O1 slow/alpha. Standardize continuous features on training people and weight each training person equally.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Held-out Brier reduction from two O1 features | -2.791e-05 | 28 | -0.006392 to 0.006779 |
| Observers with lower loss | 14 | — | — |

A positive difference means an improvement over the eye-and-stage baseline on held-out trials.

A small score change cannot identify an experience. Overlapping training folds, scalp artifacts and behavioral report noise limit inference.

[Zhang and Wamsley recordings](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux recordings](https://doi.org/10.6084/m9.figshare.22210684.v1) · [DREAM metadata v10](https://doi.org/10.26180/22133105.v10). Download the archives as `zhang.zip` and `oudiette.zip`. Run [the preparation script](../reproducibility/prepare_perspective_eeg.py) on that directory before the phase calculation. Only aggregate results are distributed here.

Run `python reproducibility/phase133_sleep_holdout.py /path/to/data`. [Calculation](../reproducibility/phase133_sleep_holdout.py) · [Full numerical result](../results/phase133_sleep_holdout.json)
