# Phase 319 — Can posterior phrase novelty distinguish recall after matching person and sleep stage?

Compare LZ78 counts on median-binarized posterior EEG. Repeat after subtracting counts from spectrum-preserving random-phase controls.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| oudiette observed phrase-count contrast | 2.4038 | -0.30769 to 5.4043 | 13 |
| oudiette contrast beyond Fourier surrogate | 0.019231 | -1.1026 to 1.2888 | 13 |
| zhang observed phrase-count contrast | 3.4776 | 1.2303 to 6.1023 | 23 |
| zhang contrast beyond Fourier surrogate | 0.04089 | -0.79467 to 0.90454 | 23 |

The control changes waveform shape and uses a single random draw per segment. A small residual can reflect noise or limited power.

[Zhang and Wamsley EEG and report labels](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux EEG and report labels](https://doi.org/10.6084/m9.figshare.22210684.v1). Use ten seconds of O1, Fp1 and eye recordings ending 20 seconds before each awakening; the input window has a further second of padding on both edges before resampling. The default target is later recollection of content (code 2). Descriptive intervals resample observers.

[Calculation](../reproducibility/phase319_dream_phrases.py) · [Numerical result](../results/phase319_dream_phrases.json)
