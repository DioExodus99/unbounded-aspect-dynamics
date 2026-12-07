# Phase 263 — Can a direction-blind timing model predict a new observer?

Compare symmetric and signed timing models, scaling features and fitting logistic regression only on the training observers. The held-out person supplies all test responses.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| Simpler held-out Brier loss | 0.16528 | 0.13948 to 0.19037 | 8 |
| Richer held-out Brier loss | 0.13372 | 0.11104 to 0.16295 | 8 |
| Paired improvement | 0.031558 | 0.018952 to 0.044817 | 8 |

Improved prediction indicates a portable directional asymmetry. The model has no neural measurements and does not distinguish sensory from decision delays.

[Original eLife study and figure source files](https://doi.org/10.7554/eLife.90841). Each interval is a descriptive percentile bootstrap of observers. The same people contributed to multiple phases.

[Calculation](../reproducibility/phase263_step_signed_model.py) · [Numerical result](../results/phase263_step_signed_model.json)
