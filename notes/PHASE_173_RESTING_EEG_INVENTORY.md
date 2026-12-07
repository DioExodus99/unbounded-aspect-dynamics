# Phase 173 — Which recordings actually enter the state test?

Which recordings actually enter the state test?

Use all archived EC, EO and sed2 resting files in the 20 non-excluded participants. Verify the file headers and byte ranges in the manifest. Analyze seconds 24–36, retaining the middle ten seconds after resampling to 250 Hz. Average-reference scalp channels, keeping eye leads separate.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Awake eyes open recordings | 20 | — | — |
| Awake eyes closed recordings | 20 | — | — |
| Pre-awakening sedation recordings | 51 | — | — |
| People | 20 | — | — |
| Finite prespecified feature cells | 2912 | — | — |

There are 51 deposited pre-awakening resting recordings; the paper describes 52 awakening attempts. A recorded state is an observable and can be scored directly.

The file names encode state and run, without an explicit yes/no experience outcome. We leave that link unresolved and analyze reports separately. Short excerpts and basic preprocessing make this an exploratory spectral analysis.

[Bajwa et al., propofol study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro ds005620 version 1.0.0](https://doi.org/10.18112/openneuro.ds005620.v1.0.0) · [Feature preparation](../reproducibility/prepare_action_sedation.py). Brier gain is the decrease in mean squared probability error. Intervals resample people and describe this sample.

Run `python reproducibility/phase173_resting_eeg_inventory.py /path/to/data`. [Calculation](../reproducibility/phase173_resting_eeg_inventory.py) · [Full numerical result](../results/phase173_resting_eeg_inventory.json)
