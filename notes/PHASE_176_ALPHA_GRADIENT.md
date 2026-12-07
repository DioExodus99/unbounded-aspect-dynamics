# Phase 176 — Does the spatial distribution of alpha change with sedation?

Does the spatial distribution of alpha change with sedation?

Calculate frontal minus occipital relative alpha power for each excerpt, then compare paired gradients.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Sedation minus awake change in frontal-minus-occipital alpha fraction | 0.1681 | 20 | 0.1205 to 0.2159 |
| Same gradient with open versus closed eyes | 0.07958 | 20 | 0.01351 to 0.1446 |

A shift in the gradient tests a spatial redistribution that whole-head averages would conceal.

Two scalp sites cannot localize generators. An anterior shift is a candidate state correlate.

[Bajwa et al., propofol study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro ds005620 version 1.0.0](https://doi.org/10.18112/openneuro.ds005620.v1.0.0) · [Feature preparation](../reproducibility/prepare_action_sedation.py). Brier gain is the decrease in mean squared probability error. Intervals resample people and describe this sample.

Run `python reproducibility/phase176_alpha_gradient.py /path/to/data`. [Calculation](../reproducibility/phase176_alpha_gradient.py) · [Full numerical result](../results/phase176_alpha_gradient.json)
