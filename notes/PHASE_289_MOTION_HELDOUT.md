# Phase 289 — Do current cue location and signed delay improve prediction in new observers?

Predict a new observer’s motion reports. The simple logistic model knows absolute delay and its square. The richer model adds signed delay, field and its interaction with absolute delay.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| Simpler held-out Brier loss | 0.20565 | 0.18728 to 0.22393 | 19 |
| Richer held-out Brier loss | 0.20497 | 0.18686 to 0.22244 | 19 |
| Paired improvement | 0.00067347 | -0.0011784 to 0.0027477 | 19 |

The comparison evaluates this bundle of three added predictors. It cannot attribute a gain to any single added term.

[Takeshima, experimental design](https://doi.org/10.1371/journal.pone.0261129) · [Public source files](https://osf.io/2x73g/). The analyses use all deposited trial records with binary responses; they do not duplicate the paper’s fitted-curve exclusions. Signed offsets are in milliseconds, positive meaning vision leads. In all comparisons each observer has equal weight.

[Calculation](../reproducibility/phase289_motion_heldout.py) · [Numerical result](../results/phase289_motion_heldout.json)
