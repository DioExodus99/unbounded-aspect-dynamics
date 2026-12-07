# Phase 327 — Does a result change when rare and common dream reports count equally?

Among held-out people who supplied both outcomes, compare average prediction gain with gain after weighting the two report types equally.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| oudiette per-person class-balanced phrase gain | 0.0012149 | -0.005262 to 0.0076103 | 18 |
| oudiette balanced minus ordinary gain in same people | -4.0954e-05 | -0.0030667 to 0.0030397 | 18 |
| zhang per-person class-balanced phrase gain | 0.0034572 | -0.0045712 to 0.011291 | 25 |
| zhang balanced minus ordinary gain in same people | 0.0014631 | -0.0051767 to 0.0075825 | 25 |

Class balancing gives sparse outcomes more influence. Neither score alone is optimal for every deployment target.

[Zhang and Wamsley EEG and report labels](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux EEG and report labels](https://doi.org/10.6084/m9.figshare.22210684.v1). Use ten seconds of O1, Fp1 and eye recordings ending 20 seconds before each awakening; the input window has a further second of padding on both edges before resampling. The default target is later recollection of content (code 2). Descriptive intervals resample observers.

[Calculation](../reproducibility/phase327_recall_balancing.py) · [Numerical result](../results/phase327_recall_balancing.json)
