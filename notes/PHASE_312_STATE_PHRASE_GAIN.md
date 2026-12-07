# Phase 312 — Does phrase parsing improve on the number of local sign changes?

Compare a state predictor based on sign changes and eye-pattern entropy with one that also includes LZ78 counts. Keep the people and probability metric identical in both models.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| Held-out gain adding dictionary counts beyond crossings | 0.033525 | -0.0020062 to 0.070304 | 20 |

Both summaries come from the same binary strings. This question concerns incremental prediction, not whether the metrics are mathematically identical.

[Bajwa et al., awakening study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro recording release](https://doi.org/10.18112/openneuro.ds005620.v1.0.0). Reanalyze 91 fixed excerpts from 20 people. Use common-average reference at O1 and F3 and a vertical eye channel, antialias to 100 Hz and take the two middle five-second windows. Equally weight people after averaging repeated sedation runs. The score target is the recorded condition.

[Calculation](../reproducibility/phase312_state_phrase_gain.py) · [Numerical result](../results/phase312_state_phrase_gain.json)
