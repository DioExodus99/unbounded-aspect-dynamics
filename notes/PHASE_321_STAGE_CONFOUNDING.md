# Phase 321 — How much does sleep-stage matching change a neural report contrast?

Recompute the posterior entropy contrast pooling stages and matching stages. Compare the answers over exactly the observers eligible for the matched estimate.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| oudiette matched minus pooled, same eligible people | 0.0044978 | 0.00011939 to 0.0098112 | 13 |
| zhang matched minus pooled, same eligible people | -0.0016681 | -0.017743 to 0.017709 | 23 |

Matching can change stage weights and discard sparse cells. The difference is a sensitivity analysis, not a purified estimate of stage causation.

[Zhang and Wamsley EEG and report labels](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux EEG and report labels](https://doi.org/10.6084/m9.figshare.22210684.v1). Use ten seconds of O1, Fp1 and eye recordings ending 20 seconds before each awakening; the input window has a further second of padding on both edges before resampling. The default target is later recollection of content (code 2). Descriptive intervals resample observers.

[Calculation](../reproducibility/phase321_stage_confounding.py) · [Numerical result](../results/phase321_stage_confounding.json)
