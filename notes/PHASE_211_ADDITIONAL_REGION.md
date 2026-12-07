# Phase 211 — Does adding prefrontal activity always improve decoding from posterior activity?

Does adding prefrontal activity always improve decoding from posterior activity?

Transcribe the Bayes factors comparing posterior-only versus posterior-plus-prefrontal decoders for two targets and two modalities. Values above one favor the tested no-improvement model.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Bayes factor favoring no decoding increase, iEEG face vs object | 1.94e+04 | — | — |
| Bayes factor favoring no decoding increase, MEG face vs object | 3.05 | — | — |
| Bayes factor favoring no decoding increase, iEEG face orientation | 1205 | — | — |
| Bayes factor favoring no decoding increase, MEG face orientation | 3.26 | — | — |
| Listed comparisons favoring no increase | 4 | — | — |

More brain regions can fail to add useful decoding information even when both carry content signals. This constrains an indiscriminate “more interaction is always better” account.

Joint decoding was tested with specified models; undetected nonlinear codes or broadcasting of already-available information remain possible.

[Cogitate Consortium, 2025, main figures, methods and preregistered contrasts](https://doi.org/10.1038/s41586-025-08888-1) · [Preregistration](https://osf.io/92tbg/). This phase re-expresses published aggregate findings. It does not refit the raw neural recordings.

Run `python reproducibility/phase211_additional_region.py /path/to/data`. [Calculation](../reproducibility/phase211_additional_region.py) · [Full numerical result](../results/phase211_additional_region.json)
