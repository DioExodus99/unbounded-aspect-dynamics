# Phase 311 — Does paired motif timing improve state predictions once local patterns are known?

Add alignment-corrected motif dependence to eye and local pattern entropies. Evaluate on people withheld from fitting and score within-state means equally.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| Local-feature Brier loss | 0.1268 | 0.078031 to 0.18274 | 20 |
| Plus joint timing Brier loss | 0.13582 | 0.085034 to 0.19475 | 20 |
| Paired Brier improvement | -0.0090199 | -0.022812 to -0.00041962 | 20 |

A joint feature may vary with the drug without improving prediction beyond simpler signals. This test addresses only the chosen statistic.

[Bajwa et al., awakening study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro recording release](https://doi.org/10.18112/openneuro.ds005620.v1.0.0). Reanalyze 91 fixed excerpts from 20 people. Use common-average reference at O1 and F3 and a vertical eye channel, antialias to 100 Hz and take the two middle five-second windows. Equally weight people after averaging repeated sedation runs. The score target is the recorded condition.

[Calculation](../reproducibility/phase311_state_motif_gain.py) · [Numerical result](../results/phase311_state_motif_gain.json)
