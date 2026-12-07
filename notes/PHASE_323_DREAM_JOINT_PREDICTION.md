# Phase 323 — Does simultaneous motif dependence add predictive information beyond both local signals?

Hold the stage, ocular and local pattern features fixed and add the shift-corrected motif dependence. Evaluate both models on each excluded person.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| oudiette held-out Brier gain from relative motif timing | 0.0010406 | -0.00094535 to 0.0031105 | 62 |
| zhang held-out Brier gain from relative motif timing | -0.0013427 | -0.0032356 to 0.00050202 | 28 |

This is a direct incremental test for the proposed form of timing dependence. A failure here would leave other channels, scales and interactions open.

[Zhang and Wamsley EEG and report labels](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux EEG and report labels](https://doi.org/10.6084/m9.figshare.22210684.v1). Use ten seconds of O1, Fp1 and eye recordings ending 20 seconds before each awakening; the input window has a further second of padding on both edges before resampling. The default target is later recollection of content (code 2). Descriptive intervals resample observers.

[Calculation](../reproducibility/phase323_dream_joint_prediction.py) · [Numerical result](../results/phase323_dream_joint_prediction.json)
