# Phase 310 — Does scalp temporal complexity add state information beyond the eye channel?

Train on other participants, balancing people and states, and predict sedation versus each waking reference. Compare ocular features alone with a model adding local scalp ordinal entropy.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| EO gain from scalp ordinal entropy | -0.0034373 | -0.015296 to 0.0046897 | 20 |
| EC gain from scalp ordinal entropy | -4.5598e-05 | -0.02115 to 0.018833 | 20 |

The result concerns state discrimination and depends on the waking baseline and preselected channels.

[Bajwa et al., awakening study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro recording release](https://doi.org/10.18112/openneuro.ds005620.v1.0.0). Reanalyze 91 fixed excerpts from 20 people. Use common-average reference at O1 and F3 and a vertical eye channel, antialias to 100 Hz and take the two middle five-second windows. Equally weight people after averaging repeated sedation runs. The score target is the recorded condition.

[Calculation](../reproducibility/phase310_state_beyond_eye.py) · [Numerical result](../results/phase310_state_beyond_eye.json)
