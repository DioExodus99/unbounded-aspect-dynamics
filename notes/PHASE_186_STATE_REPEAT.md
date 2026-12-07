# Phase 186 — Can an EEG feature vary within the same person and recorded state?

Can an EEG feature vary within the same person and recorded state?

Compute the range of occipital alpha fraction in repeated recordings under the same broad state label. Each person contributes one range.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Within-person range of O1 alpha fractions across sedation runs | 0.1191 | 18 | 0.09066 to 0.1494 |
| People with repeated runs | 18 | — | — |

Within-state variability provides a scale against which a proposed threshold should be judged.

Range increases with the number of observations. Variation cannot establish any change in what was experienced.

[Bajwa et al., propofol study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro ds005620 version 1.0.0](https://doi.org/10.18112/openneuro.ds005620.v1.0.0) · [Feature preparation](../reproducibility/prepare_action_sedation.py). Brier gain is the decrease in mean squared probability error. Intervals resample people and describe this sample.

Run `python reproducibility/phase186_state_repeat.py /path/to/data`. [Calculation](../reproducibility/phase186_state_repeat.py) · [Full numerical result](../results/phase186_state_repeat.json)
