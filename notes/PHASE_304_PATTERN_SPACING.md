# Phase 304 — Does the apparent neural complexity change depend on the time scale sampled?

Use sample spacings of 10 and 50 ms in otherwise identical posterior three-point ordinal patterns. Contrast the change due to spacing between recorded states.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| SED minus eyes closed, ordinal entropy at 50 ms spacing | 0.00019938 | -0.027775 to 0.024162 | 20 |
| Between-state difference in 50-minus-10 ms entropy | -0.016334 | -0.041567 to 0.0078415 | 20 |

This tests two specific scales with a shared recording and fixed window, with no search over the best spacing.

[Bajwa et al., awakening study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro recording release](https://doi.org/10.18112/openneuro.ds005620.v1.0.0). Reanalyze 91 fixed excerpts from 20 people. Use common-average reference at O1 and F3 and a vertical eye channel, antialias to 100 Hz and take the two middle five-second windows. Equally weight people after averaging repeated sedation runs. The score target is the recorded condition.

[Calculation](../reproducibility/phase304_pattern_spacing.py) · [Numerical result](../results/phase304_pattern_spacing.json)
