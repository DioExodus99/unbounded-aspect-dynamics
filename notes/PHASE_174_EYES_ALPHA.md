# Phase 174 — Does closing the eyes change a candidate marker during wakefulness?

Does closing the eyes change a candidate marker during wakefulness?

Compare each person’s eyes-closed and eyes-open recordings. Use the 8–13 Hz fraction of total 1–25 Hz power, with upper band edges excluded.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Eyes closed minus open occipital alpha fraction | 0.2387 | 20 | 0.1551 to 0.3227 |
| Eyes closed minus open frontal alpha fraction | 0.1591 | 20 | 0.08574 to 0.2428 |

Eye closure is a within-wake control on interpreting alpha amplitude as a binary marker of having a perspective.

The experiment labels wakefulness, without trial-by-trial descriptions of visual content.

[Bajwa et al., propofol study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro ds005620 version 1.0.0](https://doi.org/10.18112/openneuro.ds005620.v1.0.0) · [Feature preparation](../reproducibility/prepare_action_sedation.py). Brier gain is the decrease in mean squared probability error. Intervals resample people and describe this sample.

Run `python reproducibility/phase174_eyes_alpha.py /path/to/data`. [Calculation](../reproducibility/phase174_eyes_alpha.py) · [Full numerical result](../results/phase174_eyes_alpha.json)
