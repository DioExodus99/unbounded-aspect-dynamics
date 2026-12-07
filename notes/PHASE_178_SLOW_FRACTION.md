# Phase 178 — Does slow activity change while the overall amplitude remains free to vary?

Does slow activity change while the overall amplitude remains free to vary?

Measure 1–4 Hz as a fraction of 1–25 Hz power. This ratio is invariant to multiplying every sample in one channel by a constant.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Sedation minus eyes closed, C3 slow fraction | 0.2209 | 20 | 0.15 to 0.2952 |
| Sedation minus eyes closed, F3 slow fraction | 0.164 | 20 | 0.0679 to 0.2547 |

This separates a redistribution across frequencies from a uniform change in signal amplitude.

A ratio can increase if higher bands decrease. It does not establish an absolute increase in slow neural activity.

[Bajwa et al., propofol study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro ds005620 version 1.0.0](https://doi.org/10.18112/openneuro.ds005620.v1.0.0) · [Feature preparation](../reproducibility/prepare_action_sedation.py). Brier gain is the decrease in mean squared probability error. Intervals resample people and describe this sample.

Run `python reproducibility/phase178_slow_fraction.py /path/to/data`. [Calculation](../reproducibility/phase178_slow_fraction.py) · [Full numerical result](../results/phase178_slow_fraction.json)
