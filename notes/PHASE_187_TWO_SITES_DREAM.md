# Phase 187 — Do two locations help predict a reported experience beyond one location?

Do two locations help predict a reported experience beyond one location?

Use sleep EEG in the 30–10 seconds before each record ends. Add frontal to posterior alpha fraction and baseline stage and eye terms. Hold out each person in turn.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Held-out gain from a frontal alpha main effect beyond posterior alpha, stage and eye features | -0.0007705 | 28 | -0.00283 to 0.001052 |

This tests complementary prediction from a second site. A positive result could arise from two additive contributions.

New information at two sites does not imply synergistic interaction. Recall and report accessibility limit the target.

[Zhang and Wamsley recordings](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux recordings](https://doi.org/10.6084/m9.figshare.22210684.v1) · [Feature extraction and report-code reconciliation](PHASE_129_SLEEP_LABEL_AUDIT.md). The binary target is a report with recalled content unless otherwise specified. A negative response in Zhang’s two-category scheme can include forgetting.

Run `python reproducibility/phase187_two_sites_dream.py /path/to/data`. [Calculation](../reproducibility/phase187_two_sites_dream.py) · [Full numerical result](../results/phase187_two_sites_dream.json)
