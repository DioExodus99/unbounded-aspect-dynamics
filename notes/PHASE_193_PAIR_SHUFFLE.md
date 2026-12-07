# Phase 193 — Does breaking trial pairing remove the apparent interaction?

Does breaking trial pairing remove the apparent interaction?

Shuffle only frontal alpha among trials of the same observer, stage and outcome, preserving its univariate relation to each of those variables. Refit both models for 12 deterministic randomizations.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Observed mean Brier gain | -0.001252 | — | — |
| Mean after conditional shuffle | -0.001974 | — | — |
| Minimum shuffled gain | -0.004816 | — | — |
| Maximum shuffled gain | 0.0003184 | — | — |
| Fraction of rows in exchangeable cells of size two or more | 0.7987 | — | — |

If the original product performs no better than the shuffled products, there is little support for unique information in the actual pair under this test.

This is a sensitivity check, not a formal permutation p-value. Cells of size one cannot move. Labels are used only to build the null, never in deployed predictors.

[Zhang and Wamsley recordings](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux recordings](https://doi.org/10.6084/m9.figshare.22210684.v1) · [Feature extraction and report-code reconciliation](PHASE_129_SLEEP_LABEL_AUDIT.md). The binary target is a report with recalled content unless otherwise specified. A negative response in Zhang’s two-category scheme can include forgetting.

Run `python reproducibility/phase193_pair_shuffle.py /path/to/data`. [Calculation](../reproducibility/phase193_pair_shuffle.py) · [Full numerical result](../results/phase193_pair_shuffle.json)
