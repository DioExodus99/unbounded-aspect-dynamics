# Phase 109 — How much does physical contrast shift the detection threshold?

Does a brighter word against the background need the same time before masking?

Use the authors’ fitted thresholds in milliseconds. Pair the two contrast settings within person for interval accuracy and subjective visibility.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| High minus low contrast in detection, objective threshold (ms) | -10.03 | 20 | -12.64 to -7.602 |
| High minus low contrast in detection, subjective threshold (ms) | -9.711 | 20 | -13.11 to -6.544 |

A negative shift means the high-contrast condition reached the fitted criterion earlier.

Different criteria define the two thresholds. A shift in fitted threshold is not a neural latency.

[Kiefer, Frühauf and Kammer, original article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10547206/) · [Original files](https://osf.io/bgezw/)

Run `python reproducibility/phase109_mask_contrast.py /path/to/data`. [Calculation](../reproducibility/phase109_mask_contrast.py) · [Full numerical result](../results/phase109_mask_contrast.json)
