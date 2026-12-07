# Phase 188 — Does frontal-by-posterior interaction improve dream recall prediction?

Does frontal-by-posterior interaction improve dream recall prediction?

Compare the fixed additive stage, ocular and two-site alpha model with an explicit frontal-by-posterior product. All scaling and model fitting use training observers only.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Additive held-out Brier loss | 0.174 | 28 | 0.1394 to 0.2143 |
| Interaction held-out loss | 0.1752 | 28 | 0.1399 to 0.216 |
| Interaction gain | -0.001252 | 28 | -0.005634 to 0.002562 |

This is a direct test of one narrow form of the synergy-in-action hypothesis for a report instead of a state label.

Product terms capture one scale-dependent kind of interaction. They do not exhaust information synergy.

[Zhang and Wamsley recordings](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux recordings](https://doi.org/10.6084/m9.figshare.22210684.v1) · [Feature extraction and report-code reconciliation](PHASE_129_SLEEP_LABEL_AUDIT.md). The binary target is a report with recalled content unless otherwise specified. A negative response in Zhang’s two-category scheme can include forgetting.

Run `python reproducibility/phase188_dream_product.py /path/to/data`. [Calculation](../reproducibility/phase188_dream_product.py) · [Full numerical result](../results/phase188_dream_product.json)
