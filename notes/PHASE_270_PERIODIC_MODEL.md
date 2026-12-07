# Phase 270 — Does a two-peak timing model generalize better than a one-peak clock?

Compare first-harmonic logistic regression with one that can also represent two peaks around the relative phase circle. Hold out one observer at a time.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| Simpler held-out Brier loss | 0.24934 | 0.24377 to 0.25491 | 5 |
| Richer held-out Brier loss | 0.16985 | 0.13803 to 0.21399 | 5 |
| Paired improvement | 0.079494 | 0.031912 to 0.11128 | 5 |

The second harmonic can describe two response peaks without proving how neurons implement the computation. The two models differ in flexibility.

[Original eLife study and figure source files](https://doi.org/10.7554/eLife.90841). Each interval is a descriptive percentile bootstrap of observers. The same people contributed to multiple phases.

[Calculation](../reproducibility/phase270_periodic_model.py) · [Numerical result](../results/phase270_periodic_model.json)
