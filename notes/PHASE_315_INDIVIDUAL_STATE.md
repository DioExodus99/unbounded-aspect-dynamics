# Phase 315 — How often does the state-related entropy change run in the same direction across people?

Count opposing within-person directions and calculate their overall span. Use each person’s paired eyes-closed baseline.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| People with lower entropy in sedation | 7 | — | — |
| People with higher entropy in sedation | 13 | — | — |
| Worst and best change span | 0.36015 | — | — |
| Eligible people | 20 | — | — |

This tests the measured direction in short excerpts. Even complete directional agreement would not tell us which unresponsive episodes contained dreams.

[Bajwa et al., awakening study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro recording release](https://doi.org/10.18112/openneuro.ds005620.v1.0.0). Reanalyze 91 fixed excerpts from 20 people. Use common-average reference at O1 and F3 and a vertical eye channel, antialias to 100 Hz and take the two middle five-second windows. Equally weight people after averaging repeated sedation runs. The score target is the recorded condition.

[Calculation](../reproducibility/phase315_individual_state.py) · [Numerical result](../results/phase315_individual_state.json)
