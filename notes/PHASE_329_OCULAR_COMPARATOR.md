# Phase 329 — Do eye signals show the same kind of recall association as the scalp?

Compare each observer’s stage-matched report contrast in posterior and ocular ordinal entropy. Apply identical temporal sampling and normalization.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| oudiette ocular report contrast | -0.0077508 | -0.034988 to 0.019661 | 13 |
| oudiette posterior minus ocular report contrasts | 0.015524 | -0.0088794 to 0.039843 | 13 |
| zhang ocular report contrast | 0.012115 | -0.003164 to 0.029401 | 23 |
| zhang posterior minus ocular report contrasts | 0.0050296 | -0.0027787 to 0.012822 | 23 |

The eye channel is a nuisance comparator and a possible source of physiological information. Subtracting two contrasts does not clean the cortical recording.

[Zhang and Wamsley EEG and report labels](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux EEG and report labels](https://doi.org/10.6084/m9.figshare.22210684.v1). Use ten seconds of O1, Fp1 and eye recordings ending 20 seconds before each awakening; the input window has a further second of padding on both edges before resampling. The default target is later recollection of content (code 2). Descriptive intervals resample observers.

[Calculation](../reproducibility/phase329_ocular_comparator.py) · [Numerical result](../results/phase329_ocular_comparator.json)
