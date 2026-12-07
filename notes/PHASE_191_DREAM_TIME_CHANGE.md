# Phase 191 — Does the relative change across regions predict anything beyond their levels?

Does the relative change across regions predict anything beyond their levels?

Add the change in each alpha fraction from the earlier to later 20-second window. Hold latest levels, last stage and eye summaries in both models.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Held-out gain from adding changes over time | -0.002823 | 28 | -0.004574 to -0.00142 |

This tests whether the direction of the recent trajectory carries predictive evidence beyond where it finished.

Earlier windows can belong to a different sleep stage. Time relative to the file boundary has imperfect alignment to the mental event.

[Zhang and Wamsley recordings](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux recordings](https://doi.org/10.6084/m9.figshare.22210684.v1) · [Feature extraction and report-code reconciliation](PHASE_129_SLEEP_LABEL_AUDIT.md). The binary target is a report with recalled content unless otherwise specified. A negative response in Zhang’s two-category scheme can include forgetting.

Run `python reproducibility/phase191_dream_time_change.py /path/to/data`. [Calculation](../reproducibility/phase191_dream_time_change.py) · [Full numerical result](../results/phase191_dream_time_change.json)
