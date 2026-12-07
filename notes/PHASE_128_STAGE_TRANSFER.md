# Phase 128 — Does a stage-only rule transfer to a new sleep study?

Does stage improve probability estimates when an entire contributing study is left out?

Leave one study out, balance people and training studies, then predict affirmative reports using stage or the training prevalence. For unseen stages use the baseline. Score each held-out study with equal person weights. The interval resamples studies.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Study-average Brier reduction from sleep stage | 0.007321 | 18 | -0.002643 to 0.01663 |
| Held-out studies with improvement | 12 | — | — |

Positive Brier reduction means stage adds transferable information about reports in this archive.

Studies differ in wording, timing and inclusion. Neither the labels nor this score measure latent capacity directly.

[DREAM registry v10, data tables](https://doi.org/10.26180/22133105.v10) · [Database design and report definitions](https://pmc.ncbi.nlm.nih.gov/articles/PMC12350935/)

Run `python reproducibility/phase128_stage_transfer.py /path/to/data`. [Calculation](../reproducibility/phase128_stage_transfer.py) · [Full numerical result](../results/phase128_stage_transfer.json)
