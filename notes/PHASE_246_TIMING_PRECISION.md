# Phase 246 — How precise would the proposed timing contrast need to be?

How precise would the proposed timing contrast need to be?

Propagate binomial sampling variance through all eight cells of Phase 245’s difference of contrasts. Calculate normal-approximation intervals at three balanced sample sizes and solve for ±0.075 precision.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Variance coefficient for the eight-cell difference | 1.817 | — | — |
| Illustrative 95% half-width at 50 independent trials per cell | 0.3737 | — | — |
| Illustrative 95% half-width at 200 independent trials per cell | 0.1868 | — | — |
| Illustrative 95% half-width at 800 independent trials per cell | 0.09342 | — | — |
| Independent trials per cell for expected half-width <=0.075 | 1242 | — | — |

The cost of estimating a timing interaction can be much higher than estimating a single recognition rate. The calculation exposes when an apparently negative experiment would be uninformative.

The numbers assume independent binary draws and the stated illustrative rates. Real repeated trials cluster within participants; a study requires participant-level variance estimates, missingness assumptions and a separate power analysis.

[Phase 245 design and its eight cell means](PHASE_245_INTERACTION_INTERVENTION.md).

Run `python reproducibility/phase246_timing_precision.py /path/to/data`. [Calculation](../reproducibility/phase246_timing_precision.py) · [Full numerical result](../results/phase246_timing_precision.json)
