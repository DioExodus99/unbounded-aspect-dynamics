# Phase 190 — Does the interaction depend on remembering detail versus endorsing any experience?

Does the interaction depend on remembering detail versus endorsing any experience?

Oudiette recorded affirmative experiences without recall separately. Compare two targets on the same eligible recordings using the same leave-person-out models.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| recalled details interaction gain | -0.0007085 | 62 | -0.001267 to -0.0003334 |
| any affirmed experience interaction gain | -0.0004636 | 62 | -0.001389 to 0.0003343 |

A change in the result across endpoints tests whether a proposed marker depends on memory criteria.

The any-experience endpoint has only seven explicit negatives in the source. Small shifts are unstable.

[Zhang and Wamsley recordings](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux recordings](https://doi.org/10.6084/m9.figshare.22210684.v1) · [Feature extraction and report-code reconciliation](PHASE_129_SLEEP_LABEL_AUDIT.md). The binary target is a report with recalled content unless otherwise specified. A negative response in Zhang’s two-category scheme can include forgetting.

Run `python reproducibility/phase190_dream_endpoint.py /path/to/data`. [Calculation](../reproducibility/phase190_dream_endpoint.py) · [Full numerical result](../results/phase190_dream_endpoint.json)
