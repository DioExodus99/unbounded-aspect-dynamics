# Phase 113 — Does visibility improve prediction for a held-out observer?

Does knowing a person’s rating help predict their accuracy using observations from other people?

Leave each person out in turn. Estimate the correct-response probability by task, contrast and delay, then add exact rating. Smooth each cell with four training-average pseudo-observations and fall back to the simpler prediction for unseen cells.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Reduction in held-out Brier loss from adding visibility | 0.003754 | 20 | 0.001532 to 0.005923 |

Positive improvement means adding ratings improved forecasts of decisions across observers.

Predictions concern correct responses. This is within-study transfer, with overlapping training folds and descriptive intervals.

[Kiefer, Frühauf and Kammer, original article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10547206/) · [Original files](https://osf.io/bgezw/)

Run `python reproducibility/phase113_mask_transfer.py /path/to/data`. [Calculation](../reproducibility/phase113_mask_transfer.py) · [Full numerical result](../results/phase113_mask_transfer.json)
