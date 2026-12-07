# Phase 175 — Does a transition to sedation reduce overall scalp signal amplitude?

Does a transition to sedation reduce overall scalp signal amplitude?

Compare voltage standard deviations, averaging repeat sedation runs within person.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Sedation minus eyes-closed O1 amplitude (microvolts SD) | 18.19 | 20 | 8.073 to 32.43 |
| Sedation minus eyes-closed F3 amplitude (microvolts SD) | 18.93 | 20 | 11.25 to 28.55 |

A positive contrast contradicts a simple account on which reduced responsiveness always means smaller recorded signals.

Scalp voltage is influenced by synchrony, geometry, reference and artifact. It is not a measure of total neural energy or subjective intensity.

[Bajwa et al., propofol study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro ds005620 version 1.0.0](https://doi.org/10.18112/openneuro.ds005620.v1.0.0) · [Feature preparation](../reproducibility/prepare_action_sedation.py). Brier gain is the decrease in mean squared probability error. Intervals resample people and describe this sample.

Run `python reproducibility/phase175_state_amplitude.py /path/to/data`. [Calculation](../reproducibility/phase175_state_amplitude.py) · [Full numerical result](../results/phase175_state_amplitude.json)
