# Phase 240 — What size of two-site prediction benefit remains compatible with these EEG results?

What size of two-site prediction benefit remains compatible with these EEG results?

Read the person-level held-out losses from Phases 181 and 188. Check the complete descriptive bootstrap interval against three symmetric Brier-score bands chosen for sensitivity analysis.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| state descriptive upper limit on Brier gain | 0.002322 | — | — |
| state whole descriptive interval within +/-0.001 | 0 | — | — |
| state whole descriptive interval within +/-0.005 | 0 | — | — |
| state whole descriptive interval within +/-0.01 | 1 | — | — |
| dream detail descriptive upper limit on Brier gain | 0.002562 | — | — |
| dream detail whole descriptive interval within +/-0.001 | 0 | — | — |
| dream detail whole descriptive interval within +/-0.005 | 0 | — | — |
| dream detail whole descriptive interval within +/-0.01 | 1 | — | — |

This shows the resolution of these samples for one interaction coefficient. Decisions vary with the precision required.

Post hoc bands and shared cross-validation training sets preclude a formal equivalence test; failure to improve these models cannot exclude other interactions.

[State model](PHASE_181_SEDATION_INTERACTION.md) · [Dream-detail model](PHASE_188_DREAM_PRODUCT.md).

Run `python reproducibility/phase240_gain_resolution.py /path/to/data`. [Calculation](../reproducibility/phase240_gain_resolution.py) · [Full numerical result](../results/phase240_gain_resolution.json)
