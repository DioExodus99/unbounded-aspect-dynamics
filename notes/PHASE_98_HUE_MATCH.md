# Phase 98 — Matching a remembered hue without naming it

How accurately can a person select a previously seen hue without saying a color word?

Experiment 1 displayed colored disks. On estimation trials observers clicked a continuous color wheel. Here one disk was shown. We use shortest angular error and give each person equal weight. An independent uniform guess has expected absolute error 90°.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Mean absolute angular error (degrees) | 21.61 | 27 | 17.81 to 26.12 |
| Uniform random matching benchmark (degrees) | 90 | — | — |
| Advantage over uniform guessing (degrees) | 68.39 | 27 | 63.88 to 72.19 |
| Color-wheel trials | 6387 | — | — |

Smaller errors indicate that a specific hue was retained. The task can be performed without a spoken color label.

Inner speech and learned categories remain possible. The measure includes visual memory and motor selection. Unless specified otherwise, intervals in this series resample people 3,000 times. These exploratory intervals are unadjusted for the number of comparisons.

[Skóra et al., 2021, experiments 1–3](https://doi.org/10.1016/j.concog.2021.103197) · [Original data and methods](https://osf.io/5r4cx/)

Run `python reproducibility/phase98_hue_match.py /path/to/data`. [Calculation](../reproducibility/phase98_hue_match.py) · [Full numerical result](../results/phase98_hue_match.json)
