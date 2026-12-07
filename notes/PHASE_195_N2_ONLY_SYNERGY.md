# Phase 195 — Does the result hold within N2 without a stage contrast?

Does the result hold within N2 without a stage contrast?

Restrict both training and testing to N2. Stage is constant, leaving ocular terms and the two alpha powers in the base model.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| N2 content reports | 68 | — | — |
| N2 eligible reports | 105 | — | — |
| Within-N2 held-out gain | -0.00965 | 25 | -0.01891 to -0.001478 |

This removes a coarse state difference as an explanation for predicting a report.

It sharply reduces data per person. Residual within-stage heterogeneity and recall remain.

[Zhang and Wamsley recordings](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux recordings](https://doi.org/10.6084/m9.figshare.22210684.v1) · [Feature extraction and report-code reconciliation](PHASE_129_SLEEP_LABEL_AUDIT.md). The binary target is a report with recalled content unless otherwise specified. A negative response in Zhang’s two-category scheme can include forgetting.

Run `python reproducibility/phase195_n2_only_synergy.py /path/to/data`. [Calculation](../reproducibility/phase195_n2_only_synergy.py) · [Full numerical result](../results/phase195_n2_only_synergy.json)
