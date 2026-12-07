# Phase 326 — How much do people who never change their report contribute to prediction scores?

Train with all other people, then score the joint timing feature only on held-out people who gave both response classes.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| oudiette variable reporters | 18 | — | — |
| oudiette timing gain among variable reporters | 0.0043712 | -0.00082001 to 0.0087789 | 18 |
| zhang variable reporters | 25 | — | — |
| zhang timing gain among variable reporters | -0.0010291 | -0.0029763 to 0.00086701 | 25 |

This changes the target population and selects people using observed outcomes. It is a sensitivity check on scoring, not a deployable selection rule.

[Zhang and Wamsley EEG and report labels](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux EEG and report labels](https://doi.org/10.6084/m9.figshare.22210684.v1). Use ten seconds of O1, Fp1 and eye recordings ending 20 seconds before each awakening; the input window has a further second of padding on both edges before resampling. The default target is later recollection of content (code 2). Descriptive intervals resample observers.

[Calculation](../reproducibility/phase326_variable_reporters.py) · [Numerical result](../results/phase326_variable_reporters.json)
