# Phase 273 — How much response information survives after folding the phase circle in half?

Within each observer estimate plug-in mutual information between the binary simultaneity report and relative phase. Merge phases separated by half a cycle and recompute.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| Full phase-label information (bits) | 0.42098 | 0.24116 to 0.58841 | 5 |
| Half-cycle-folded information (bits) | 0.39748 | 0.21336 to 0.56655 | 5 |
| Loss under folding (bits) | 0.023501 | 0.018347 to 0.029935 | 5 |

Plug-in information is biased upward with finite samples, especially for the larger alphabet. A small difference alone does not establish half-cycle invariance.

[Original eLife study and figure source files](https://doi.org/10.7554/eLife.90841). Each interval is a descriptive percentile bootstrap of observers. The same people contributed to multiple phases.

[Calculation](../reproducibility/phase273_folded_phase.py) · [Numerical result](../results/phase273_folded_phase.json)
