# Phase 325 — Can changing the definition of a positive report change the predicted benefit?

Use the same Oudiette/Lacaux recordings twice. First classify recalled content, then classify any affirmed experience, including experience without remembered details.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| detailed positive records | 214 | — | — |
| detailed added timing gain | 0.0010406 | -0.00094535 to 0.0031105 | 62 |
| any affirmed experience positive records | 228 | — | — |
| any affirmed experience added timing gain | -7.6091e-05 | -0.00032119 to 0.00016085 | 62 |

Only seven explicit negative reports occur in this source. Similar scoring can be achieved by predicting the frequent class, so model improvements must be compared to a baseline.

[Zhang and Wamsley EEG and report labels](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux EEG and report labels](https://doi.org/10.6084/m9.figshare.22210684.v1). Use ten seconds of O1, Fp1 and eye recordings ending 20 seconds before each awakening; the input window has a further second of padding on both edges before resampling. The default target is later recollection of content (code 2). Descriptive intervals resample observers.

[Calculation](../reproducibility/phase325_dream_target_definition.py) · [Numerical result](../results/phase325_dream_target_definition.json)
