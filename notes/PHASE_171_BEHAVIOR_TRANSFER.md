# Phase 171 — Does behavioral nonadditivity travel to a different experiment?

Does behavioral nonadditivity travel to a different experiment?

Fit in one entire dataset and score in the other using its native rating normalized to 0–1. Compare interaction versus additive models in both directions.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| motion to energy, held-out Brier gain | 0.003041 | 56 | 0.002141 to 0.003996 |
| energy to motion, held-out Brier gain | 0.0008209 | 24 | 0.0002022 to 0.001481 |

An effect that only fits one task is a weak candidate for a universal interaction.

Response scales, modalities, deadlines and sample composition differ. A transfer failure could reflect any of these differences.

[Confidence Database and coding scheme](https://pmc.ncbi.nlm.nih.gov/articles/PMC7565481/) · [Gherman and Philiastides, motion](https://doi.org/10.7554/eLife.38293) · [Faivre et al., sensory discrimination](https://doi.org/10.1523/JNEUROSCI.0322-17.2017) · [Adler and Ma, category decisions](https://doi.org/10.1371/journal.pcbi.1006572). Confidence concerns being correct. It is distinct from a direct question about phenomenal visibility.

Run `python reproducibility/phase171_behavior_transfer.py /path/to/data`. [Calculation](../reproducibility/phase171_behavior_transfer.py) · [Full numerical result](../results/phase171_behavior_transfer.json)
