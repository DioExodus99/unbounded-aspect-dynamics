# Phase 76 — Does an unusual brain signal precede a sleeper’s reply?

We tested a specific version of the anomaly idea. For each person, how far did the second of EEG before a cue depart from that person’s usual N2 sleep? We scored four published measurements: delta and beta power, permutation entropy, and theta-band weighted symbolic mutual information. We compared the unsigned distance with a model that also knows which measurements rose or fell. The outcome was the authors’ scored motor reply. [Methods](https://doi.org/10.1038/s41593-023-01449-7) · [Marker table and codebook](https://osf.io/gbtjd/)

For each person with at least 20 N2 rows, a random half supplied an unlabelled personal baseline. We centered on its median, divided by 1.4826 times its median absolute deviation, limited each signed value to ±5, and took log(1 + root-mean-square distance). We fitted logistic regressions on other participants in the same cohort, weighting each training person equally. A constant prediction used the training participants’ average response rate. Each held-out person contributed equally to the Brier score, the mean squared probability error. Lower is better.

| Held-out N2 cohort | People | Responsive / scored | Constant | Distance only | Four signed measurements | Signed + distance |
|---|---:|---:|---:|---:|---:|---:|
| Healthy | 19 | 42 / 671 | .059979 | .060152 | .060226 | .060362 |
| Narcolepsy | 23 | 139 / 774 | .145851 | .146675 | .146773 | .147168 |

In both groups the unsigned distance slightly worsened the signed model. The direction held for all three baseline splits. This weakens this four-measure definition of anomaly as a general signal of impending responsiveness. Distance ignores direction, and many ordinary changes can produce the same distance. The data contain no direct experience label. The original marker normalization and our random calibration are retrospective. The marker file lacks identifiers that uniquely link these rows to the Phase 75 item-memory judgements. [Code](../reproducibility/phase76_anomaly.py) · [All splits and within-person discrimination](../results/phase76_anomaly.json)
