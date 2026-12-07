# Phase 322 — Can local EEG order predict recalled detail in observers the model has never seen?

Predict detailed recall in a held-out person from stage indicators and eye-channel entropy and amplitude. Add frontal and posterior ordinal entropy.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| oudiette held-out gain over stage and ocular features | 5.3379e-06 | -0.0027728 to 0.0029424 | 62 |
| zhang held-out gain over stage and ocular features | -0.0017744 | -0.0071295 to 0.0033799 | 28 |

Training people have equal total weight. Shared training folds and few negative reports make the participant intervals descriptive.

[Zhang and Wamsley EEG and report labels](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux EEG and report labels](https://doi.org/10.6084/m9.figshare.22210684.v1). Use ten seconds of O1, Fp1 and eye recordings ending 20 seconds before each awakening; the input window has a further second of padding on both edges before resampling. The default target is later recollection of content (code 2). Descriptive intervals resample observers.

[Calculation](../reproducibility/phase322_dream_local_prediction.py) · [Numerical result](../results/phase322_dream_local_prediction.json)
