# Phase 184 — Does a spectral classifier depend on the waking baseline?

Does a spectral classifier depend on the waking baseline?

Compare an eye-only model with an eye-plus-cortical model separately against eyes-open and eyes-closed waking recordings.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| EO comparison, gain over ocular model | 0.04269 | 20 | 0.01076 to 0.07465 |
| EC comparison, gain over ocular model | 0.1512 | 20 | 0.1102 to 0.1897 |

Differences reveal how the reference condition can change the usefulness of the very same neural measurements.

Both comparisons reuse the sedation recordings. A contrast between the two scores is not an independent replication.

[Bajwa et al., propofol study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro ds005620 version 1.0.0](https://doi.org/10.18112/openneuro.ds005620.v1.0.0) · [Feature preparation](../reproducibility/prepare_action_sedation.py). Brier gain is the decrease in mean squared probability error. Intervals resample people and describe this sample.

Run `python reproducibility/phase184_state_baseline.py /path/to/data`. [Calculation](../reproducibility/phase184_state_baseline.py) · [Full numerical result](../results/phase184_state_baseline.json)
