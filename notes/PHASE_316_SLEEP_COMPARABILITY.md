# Phase 316 — Can the waveform collection support a within-person test at fixed sleep stage?

Count person-by-stage cells that have EEG for both detailed recall and another scored response. Compare eligible pairs with total labeled windows.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| oudiette labeled EEG recordings | 235 | — | — |
| oudiette matched person-stage cells | 13 | — | — |
| oudiette people with a within-stage report contrast | 13 | — | — |
| zhang labeled EEG recordings | 308 | — | — |
| zhang matched person-stage cells | 29 | — | — |
| zhang people with a within-stage report contrast | 23 | — | — |

A large recording count can conceal limited information for within-stage contrasts. Missing report labels stay missing.

[Zhang and Wamsley EEG and report labels](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux EEG and report labels](https://doi.org/10.6084/m9.figshare.22210684.v1). Use ten seconds of O1, Fp1 and eye recordings ending 20 seconds before each awakening; the input window has a further second of padding on both edges before resampling. The default target is later recollection of content (code 2). Descriptive intervals resample observers.

[Calculation](../reproducibility/phase316_sleep_comparability.py) · [Numerical result](../results/phase316_sleep_comparability.json)
