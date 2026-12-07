# Phase 345 — What sample precision did the matched flash sessions achieve?

Use dispersion of observed person-level fission timing contrasts, averaged over both settings. Compute achieved half-width and solve for sample sizes at two precision goals under the same protocol.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| Paired people | 21 | — | — |
| SD of individual two-session timing contrasts | 0.20008 | — | — |
| Approximate t-interval half-width at observed n | 0.091077 | — | — |
| Planning people for half-width 0.1, plug-in SD | 18 | — | — |
| Planning people for half-width 0.05, plug-in SD | 64 | — | — |

This estimates precision for a near–far sensory contrast. A new eight-cell interaction requires its own participant covariance and missingness estimate; these values cannot serve as its power calculation.

[Flanagan et al. public response tables](https://osf.io/ew7jm/) · [Eight-cell precision illustration](PHASE_246_TIMING_PRECISION.md).

[Calculation](../reproducibility/phase345_subject_precision.py) · [Numerical result](../results/phase345_subject_precision.json)
