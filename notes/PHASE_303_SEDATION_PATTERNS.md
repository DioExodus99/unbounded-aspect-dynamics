# Phase 303 — Do the short sequences of neural voltage changes become more ordered under sedation?

Count the six possible orderings of three successive voltage samples. Compute their Shannon entropy divided by log2(6), then compare states within each person. This measures local order rather than absolute voltage.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| SED minus eyes closed, posterior normalized ordinal entropy | 0.016533 | -0.02339 to 0.053794 | 20 |
| SED minus eyes open | -0.013635 | -0.048425 to 0.01882 | 20 |
| Recordings passing signal checks | 91 | — | — |

Filtering and spectral slowing can change small-scale waveform order. The excerpts have no trial-linked introspective report in this analysis.

[Bajwa et al., awakening study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro recording release](https://doi.org/10.18112/openneuro.ds005620.v1.0.0). Reanalyze 91 fixed excerpts from 20 people. Use common-average reference at O1 and F3 and a vertical eye channel, antialias to 100 Hz and take the two middle five-second windows. Equally weight people after averaging repeated sedation runs. The score target is the recorded condition.

[Calculation](../reproducibility/phase303_sedation_patterns.py) · [Numerical result](../results/phase303_sedation_patterns.json)
