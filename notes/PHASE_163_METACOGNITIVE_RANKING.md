# Phase 163 — Does certainty reliably rank this observer’s correct choices above errors?

Does certainty reliably rank this observer’s correct choices above errors?

Calculate within-person area under the ROC curve for correct versus incorrect trials, counting tied confidence ranks as half. Average people within each study.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| motion within-person confidence AUC | 0.6984 | 24 | 0.6667 to 0.7272 |
| energy within-person confidence AUC | 0.6417 | 56 | 0.629 to 0.6538 |
| category within-person confidence AUC | 0.5975 | 11 | 0.5822 to 0.6119 |

A value above .5 means a random correct trial tends to receive higher confidence than a random error.

AUC measures metacognitive discrimination. It cannot measure how a particular color or motion feels.

[Confidence Database and coding scheme](https://pmc.ncbi.nlm.nih.gov/articles/PMC7565481/) · [Gherman and Philiastides, motion](https://doi.org/10.7554/eLife.38293) · [Faivre et al., sensory discrimination](https://doi.org/10.1523/JNEUROSCI.0322-17.2017) · [Adler and Ma, category decisions](https://doi.org/10.1371/journal.pcbi.1006572). Confidence concerns being correct. It is distinct from a direct question about phenomenal visibility.

Run `python reproducibility/phase163_metacognitive_ranking.py /path/to/data`. [Calculation](../reproducibility/phase163_metacognitive_ranking.py) · [Full numerical result](../results/phase163_metacognitive_ranking.json)
