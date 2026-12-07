# Phase 185 — Can the order of sedation episodes alter a proposed marker?

Can the order of sedation episodes alter a proposed marker?

Compare first and third archived sedation runs only in people with both. Use a fixed excerpt and feature across episodes.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Third minus first run, O1 spectral entropy | -0.08718 | 13 | -0.1911 to 0.01913 |
| People with any archived sedation run | 20 | — | — |
| With both first and third runs | 13 | — | — |

A within-person run contrast checks whether episodes are exchangeable even though the categorical state label is unchanged.

Drug exposure, elapsed time and selection for later attempts can vary together.

[Bajwa et al., propofol study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro ds005620 version 1.0.0](https://doi.org/10.18112/openneuro.ds005620.v1.0.0) · [Feature preparation](../reproducibility/prepare_action_sedation.py). Brier gain is the decrease in mean squared probability error. Intervals resample people and describe this sample.

Run `python reproducibility/phase185_episode_order.py /path/to/data`. [Calculation](../reproducibility/phase185_episode_order.py) · [Full numerical result](../results/phase185_episode_order.json)
