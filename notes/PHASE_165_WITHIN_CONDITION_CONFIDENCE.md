# Phase 165 — Can confidence change while the recorded physical difficulty and choice accuracy stay fixed?

Can confidence change while the recorded physical difficulty and choice accuracy stay fixed?

Compare repeated orientation-category judgments within person, task, difficulty code and correctness. Require at least ten trials per cell.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Fraction of eligible cells using multiple confidence ratings | 1 | 11 | 1 to 1 |
| Eligible person-task-difficulty-accuracy cells | 264 | — | — |

Multiple ratings show what these covariates fail to determine about reported certainty.

Actual orientation and evidence still vary within difficulty level. Rating variation alone does not identify a cause.

[Confidence Database and coding scheme](https://pmc.ncbi.nlm.nih.gov/articles/PMC7565481/) · [Gherman and Philiastides, motion](https://doi.org/10.7554/eLife.38293) · [Faivre et al., sensory discrimination](https://doi.org/10.1523/JNEUROSCI.0322-17.2017) · [Adler and Ma, category decisions](https://doi.org/10.1371/journal.pcbi.1006572). Confidence concerns being correct. It is distinct from a direct question about phenomenal visibility.

Run `python reproducibility/phase165_within_condition_confidence.py /path/to/data`. [Calculation](../reproducibility/phase165_within_condition_confidence.py) · [Full numerical result](../results/phase165_within_condition_confidence.json)
