# Phase 324 — Which travels farther between laboratories, local patterns or their timing relationship?

Train on one entire laboratory cohort, predict the other on stages represented in training, then reverse directions. Report the incremental improvement in each direction.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| zhang to oudiette, local added gain | 0.0021198 | -0.0091446 to 0.012228 | 62 |
| oudiette to zhang, local added gain | 0 | 0 to 0 | 28 |
| zhang to oudiette, joint added gain | -0.00022232 | -0.0010964 to 0.0005416 | 62 |
| oudiette to zhang, joint added gain | 0 | 0 to 0 | 28 |

Montages, report conventions and class prevalences differ between studies. A successful cross-person result in one laboratory is not evidence of transport until tested.

[Zhang and Wamsley EEG and report labels](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux EEG and report labels](https://doi.org/10.6084/m9.figshare.22210684.v1). Use ten seconds of O1, Fp1 and eye recordings ending 20 seconds before each awakening; the input window has a further second of padding on both edges before resampling. The default target is later recollection of content (code 2). Descriptive intervals resample observers.

[Calculation](../reproducibility/phase324_dream_motif_transfer.py) · [Numerical result](../results/phase324_dream_motif_transfer.json)
