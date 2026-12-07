# Phase 317 — Is posterior temporal disorder higher before a detailed dream report?

Contrast the posterior three-sample pattern entropy preceding detailed recall versus other reports within the same person and sleep stage, then average across contributing observers.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| oudiette detailed minus other, matched posterior ordinal entropy | 0.0077735 | -0.005883 to 0.020503 | 13 |
| zhang detailed minus other, matched posterior ordinal entropy | 0.017144 | 0.0003273 to 0.037068 | 23 |

Code zero can include forgetting in the Zhang archive. A recall contrast cannot directly identify prior presence or absence of experience.

[Zhang and Wamsley EEG and report labels](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux EEG and report labels](https://doi.org/10.6084/m9.figshare.22210684.v1). Use ten seconds of O1, Fp1 and eye recordings ending 20 seconds before each awakening; the input window has a further second of padding on both edges before resampling. The default target is later recollection of content (code 2). Descriptive intervals resample observers.

[Calculation](../reproducibility/phase317_dream_motif_entropy.py) · [Numerical result](../results/phase317_dream_motif_entropy.json)
