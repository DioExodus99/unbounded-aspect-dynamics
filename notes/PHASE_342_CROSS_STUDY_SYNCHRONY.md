# Phase 342 — Does a timing curve learned in one lab predict synchrony judgments in another?

Train a logistic curve on absolute delay and delay squared. Apply it unchanged to the other study within the shared 0–400 ms range; compare to the constant rate from training. Repeat in reverse. Absolute lag avoids sign-convention assumptions.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| step to field held-out Brier gain over source base rate | 0.14711 | 0.12363 to 0.16726 | 21 |
| step to field signed probability bias | -0.049451 | -0.1034 to 0.0026358 | 21 |
| field to step held-out Brier gain over source base rate | 0.14944 | 0.11069 to 0.18835 | 8 |
| field to step signed probability bias | 0.028986 | -0.021222 to 0.075653 | 8 |

A transferable curve supports a recurring relation between external delay and perception. Different grids and opposing offset directions can hide calibration differences.

[Parise and Ernst, transient stimuli](https://doi.org/10.7554/eLife.90841) · [Takeshima, visual field and temporal judgments](https://doi.org/10.1371/journal.pone.0261129). Data remain in their original studies.

[Calculation](../reproducibility/phase342_cross_study_synchrony.py) · [Numerical result](../results/phase342_cross_study_synchrony.json)
