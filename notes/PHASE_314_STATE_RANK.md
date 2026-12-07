# Phase 314 — Does a participant with higher waking complexity also rank higher under sedation?

Rank people by their mean posterior motif entropy under each state. Compare rank portability across sedation and across the two waking conditions.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| People paired | 20 | — | — |
| Spearman eyes closed vs sedation | 0.10075 | — | — |
| Spearman eyes open vs closed | 0.67519 | — | — |

Person-specific anatomy, noise and drug response can all contribute. A rank relationship cannot establish an individual awareness threshold.

[Bajwa et al., awakening study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro recording release](https://doi.org/10.18112/openneuro.ds005620.v1.0.0). Reanalyze 91 fixed excerpts from 20 people. Use common-average reference at O1 and F3 and a vertical eye channel, antialias to 100 Hz and take the two middle five-second windows. Equally weight people after averaging repeated sedation runs. The score target is the recorded condition.

[Calculation](../reproducibility/phase314_state_rank.py) · [Numerical result](../results/phase314_state_rank.json)
