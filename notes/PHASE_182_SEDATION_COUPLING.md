# Phase 182 — Does measured timing improve an additive power model?

Does measured timing improve an additive power model?

Compare the two-power model to the same model plus the observed-minus-shifted envelope measure from Phase 180.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Held-out gain from actual envelope alignment | -0.002067 | 20 | -0.006703 to 0.002189 |
| People with improvement | 11 | — | — |

This tests information in time ordering that is absent from an instantaneous product of average channel powers.

Ten seconds may undersample longer interactions. Improvements could be physiological or artifactual.

[Bajwa et al., propofol study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro ds005620 version 1.0.0](https://doi.org/10.18112/openneuro.ds005620.v1.0.0) · [Feature preparation](../reproducibility/prepare_action_sedation.py). Brier gain is the decrease in mean squared probability error. Intervals resample people and describe this sample.

Run `python reproducibility/phase182_sedation_coupling.py /path/to/data`. [Calculation](../reproducibility/phase182_sedation_coupling.py) · [Full numerical result](../results/phase182_sedation_coupling.json)
