# Phase 307 — Does simply counting sign changes capture the state dependence?

Compute the fraction of successive above/below-median symbols that switch. A change would supply a simpler account for some variation in more elaborate complexity indices.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| SED minus eyes closed, posterior median-crossing fraction | -0.012258 | -0.071793 to 0.061458 | 20 |
| SED minus eyes closed, frontal fraction | 0.020082 | -0.038168 to 0.088088 | 20 |

Crossing counts ignore the actual order of intervals between crossings and are sensitive to the preceding filter.

[Bajwa et al., awakening study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro recording release](https://doi.org/10.18112/openneuro.ds005620.v1.0.0). Reanalyze 91 fixed excerpts from 20 people. Use common-average reference at O1 and F3 and a vertical eye channel, antialias to 100 Hz and take the two middle five-second windows. Equally weight people after averaging repeated sedation runs. The score target is the recorded condition.

[Calculation](../reproducibility/phase307_sedation_crossings.py) · [Numerical result](../results/phase307_sedation_crossings.json)
