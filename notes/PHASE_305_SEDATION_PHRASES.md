# Phase 305 — Does an information-compression measure give a state contrast on the same waveforms?

Binarize each detrended five-second signal at its own median, count LZ78 dictionary phrases and average the two counts. All input strings have 500 samples.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| Posterior SED minus eyes closed, phrases per 500 binary samples | -9.3458 | -13.283 to -5.4583 | 20 |
| Frontal SED minus eyes closed | -2.4167 | -6.9466 to 1.7752 | 20 |

A finite dictionary phrase count is a proxy for novelty of signal patterns. It is not an estimate of algorithmic complexity of a brain or a perturbational complexity index.

[Bajwa et al., awakening study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro recording release](https://doi.org/10.18112/openneuro.ds005620.v1.0.0). Reanalyze 91 fixed excerpts from 20 people. Use common-average reference at O1 and F3 and a vertical eye channel, antialias to 100 Hz and take the two middle five-second windows. Equally weight people after averaging repeated sedation runs. The score target is the recorded condition.

[Calculation](../reproducibility/phase305_sedation_phrases.py) · [Numerical result](../results/phase305_sedation_phrases.json)
