# Phase 313 — Do short recordings stay equally stationary across waking and sedation?

Subtract posterior ordinal entropy in the first five seconds from that in the second five seconds. Compare absolute and signed changes across states.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| SED minus eyes closed, absolute entropy drift between halves | 0.0040888 | -0.016947 to 0.018398 | 20 |
| Signed drift difference | -0.010441 | -0.030594 to 0.0053361 | 20 |

An absolute difference includes estimator variability as well as true temporal change. A ten-second sample cannot characterize the entire clinical episode.

[Bajwa et al., awakening study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro recording release](https://doi.org/10.18112/openneuro.ds005620.v1.0.0). Reanalyze 91 fixed excerpts from 20 people. Use common-average reference at O1 and F3 and a vertical eye channel, antialias to 100 Hz and take the two middle five-second windows. Equally weight people after averaging repeated sedation runs. The score target is the recorded condition.

[Calculation](../reproducibility/phase313_within_segment.py) · [Numerical result](../results/phase313_within_segment.json)
