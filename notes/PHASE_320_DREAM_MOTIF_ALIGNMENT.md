# Phase 320 — Does coordinated front-to-back motif timing track recalled content?

Calculate the report contrast using both simultaneous motif mutual information and its excess over shifted pairs. Use the same person and stage wherever a comparison is available.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| oudiette raw motif information contrast (bits) | 0.011434 | -0.0248 to 0.056449 | 13 |
| oudiette shift-corrected contrast (bits) | 0.011573 | -0.024617 to 0.055615 | 13 |
| zhang raw motif information contrast (bits) | 0.042393 | -0.025812 to 0.12071 | 23 |
| zhang shift-corrected contrast (bits) | 0.045953 | -0.020053 to 0.12209 | 23 |

Two-channel dependence can arise from common physiological inputs, volume conduction or eye movements. No causal direction is estimated.

[Zhang and Wamsley EEG and report labels](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux EEG and report labels](https://doi.org/10.6084/m9.figshare.22210684.v1). Use ten seconds of O1, Fp1 and eye recordings ending 20 seconds before each awakening; the input window has a further second of padding on both edges before resampling. The default target is later recollection of content (code 2). Descriptive intervals resample observers.

[Calculation](../reproducibility/phase320_dream_motif_alignment.py) · [Numerical result](../results/phase320_dream_motif_alignment.json)
