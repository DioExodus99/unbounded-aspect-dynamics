# Phase 181 — Is the state interaction reproducible in new participants?

Is the state interaction reproducible in new participants?

Hold each person out. Predict sedation vs eyes closed with two standardized alpha fractions, then add their product. Balance each participant and state during fitting and scoring.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Additive Brier loss | 0.1095 | 20 | 0.07124 to 0.1552 |
| Product-model Brier loss | 0.1116 | 20 | 0.07236 to 0.1567 |
| Gain from product beyond both main effects | -0.002172 | 20 | -0.007424 to 0.002322 |

Improvement would support nonadditive information about state under this model and scale. Two useful signals alone are insufficient for this conclusion.

Even a successful state discriminator does not show whether a sedated person is dreaming. Intervals treat held-out scores descriptively.

[Bajwa et al., propofol study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro ds005620 version 1.0.0](https://doi.org/10.18112/openneuro.ds005620.v1.0.0) · [Feature preparation](../reproducibility/prepare_action_sedation.py). Brier gain is the decrease in mean squared probability error. Intervals resample people and describe this sample.

Run `python reproducibility/phase181_sedation_interaction.py /path/to/data`. [Calculation](../reproducibility/phase181_sedation_interaction.py) · [Full numerical result](../results/phase181_sedation_interaction.json)
