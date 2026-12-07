# Phase 177 — Does the frequency distribution become less diverse during sedation?

Does the frequency distribution become less diverse during sedation?

Use Shannon entropy of normalized Welch power from 1 to below 25 Hz, divided by the maximum for these bins. Compare both waking reference conditions.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Sedation minus eyes closed, O1 normalized spectral entropy | -0.1026 | 20 | -0.1744 to -0.03138 |
| Sedation minus eyes open, O1 normalized spectral entropy | -0.07911 | 20 | -0.1387 to -0.01525 |

Sensitivity to the baseline helps decide whether spectral diversity is a robust state feature.

Spectral entropy measures frequency concentration. It is different from perturbational complexity, neural synergy and phenomenal richness.

[Bajwa et al., propofol study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro ds005620 version 1.0.0](https://doi.org/10.18112/openneuro.ds005620.v1.0.0) · [Feature preparation](../reproducibility/prepare_action_sedation.py). Brier gain is the decrease in mean squared probability error. Intervals resample people and describe this sample.

Run `python reproducibility/phase177_spectral_entropy.py /path/to/data`. [Calculation](../reproducibility/phase177_spectral_entropy.py) · [Full numerical result](../results/phase177_spectral_entropy.json)
