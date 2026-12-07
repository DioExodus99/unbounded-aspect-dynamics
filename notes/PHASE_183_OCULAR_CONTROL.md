# Phase 183 — Does temporal coupling help once eye activity is available?

Does temporal coupling help once eye activity is available?

Add vertical-eye slow and horizontal-eye alpha fractions to both models before adding cortical alignment. Hold out entire people.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Gain from temporal alignment after eye-channel adjustment | -0.006256 | 20 | -0.01452 to -0.0006786 |

This controls an alternative source of measurable alignment and state separation.

Two eye summaries cannot remove all ocular, muscle, volume-conduction or reference effects.

[Bajwa et al., propofol study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro ds005620 version 1.0.0](https://doi.org/10.18112/openneuro.ds005620.v1.0.0) · [Feature preparation](../reproducibility/prepare_action_sedation.py). Brier gain is the decrease in mean squared probability error. Intervals resample people and describe this sample.

Run `python reproducibility/phase183_ocular_control.py /path/to/data`. [Calculation](../reproducibility/phase183_ocular_control.py) · [Full numerical result](../results/phase183_ocular_control.json)
