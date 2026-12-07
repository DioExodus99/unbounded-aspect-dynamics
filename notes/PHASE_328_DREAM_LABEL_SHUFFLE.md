# Phase 328 — Does the dream timing score survive re-pairing neural records with report labels?

Shuffle report labels only within the same person and sleep stage. Keep all EEG waveforms, feature pairs and response frequencies fixed. Compare the actual matched contrast with 150 deterministic permutations.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| Observed matched timing contrast (bits) | 0.045953 | — | — |
| Conditional shuffle mean | 0.00063556 | — | — |
| Shuffle 2.5th percentile | -0.075401 | — | — |
| Shuffle 97.5th percentile | 0.079983 | — | — |

This randomization assumes exchangeability within each cell; serial drift can violate it. The percentiles summarize a reference distribution, not a population interval.

[Zhang and Wamsley EEG and report labels](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux EEG and report labels](https://doi.org/10.6084/m9.figshare.22210684.v1). Use ten seconds of O1, Fp1 and eye recordings ending 20 seconds before each awakening; the input window has a further second of padding on both edges before resampling. The default target is later recollection of content (code 2). Descriptive intervals resample observers.

[Calculation](../reproducibility/phase328_dream_label_shuffle.py) · [Numerical result](../results/phase328_dream_label_shuffle.json)
