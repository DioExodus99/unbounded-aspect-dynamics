# Phase 189 — Does the same two-site rule work when the lab changes?

Does the same two-site rule work when the lab changes?

Train and test in opposite laboratories, then reverse. Use only stages seen in training. Test whether the additional product improves probability estimates beyond both regional powers.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| zhang to oudiette product gain | 0.001215 | 62 | -0.003136 to 0.00505 |
| oudiette to zhang product gain | -3.35e-05 | 28 | -0.0001224 to 3.641e-05 |

Consistent improvement both ways would be stronger evidence of portability than a favorable within-lab result.

Source and target populations, prevalence and report categories differ. Only two laboratories are represented.

[Zhang and Wamsley recordings](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux recordings](https://doi.org/10.6084/m9.figshare.22210684.v1) · [Feature extraction and report-code reconciliation](PHASE_129_SLEEP_LABEL_AUDIT.md). The binary target is a report with recalled content unless otherwise specified. A negative response in Zhang’s two-category scheme can include forgetting.

Run `python reproducibility/phase189_dream_product_transfer.py /path/to/data`. [Calculation](../reproducibility/phase189_dream_product_transfer.py) · [Full numerical result](../results/phase189_dream_product_transfer.json)
