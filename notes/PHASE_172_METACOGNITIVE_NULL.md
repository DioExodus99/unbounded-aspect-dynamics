# Phase 172 — Can correct discrimination and informative confidence dissociate mathematically?

Can correct discrimination and informative confidence dissociate mathematically?

Break the rating-to-trial pairing 50 times while preserving every original decision, physical target and observer’s confidence histogram.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Observed confidence AUC | 0.6984 | 24 | 0.6667 to 0.7272 |
| AUC after shuffling ratings within person | 0.5004 | 24 | 0.4978 to 0.5031 |
| Original and shuffled decision accuracy | 0.7598 | 24 | 0.7389 to 0.7806 |

The same discrimination accuracy can coexist with different information in the confidence scale. The shuffle is a computational negative control.

It manipulates a saved table and makes no claim about anyone’s experience during the original task.

[Confidence Database and coding scheme](https://pmc.ncbi.nlm.nih.gov/articles/PMC7565481/) · [Gherman and Philiastides, motion](https://doi.org/10.7554/eLife.38293) · [Faivre et al., sensory discrimination](https://doi.org/10.1523/JNEUROSCI.0322-17.2017) · [Adler and Ma, category decisions](https://doi.org/10.1371/journal.pcbi.1006572). Confidence concerns being correct. It is distinct from a direct question about phenomenal visibility.

Run `python reproducibility/phase172_metacognitive_null.py /path/to/data`. [Calculation](../reproducibility/phase172_metacognitive_null.py) · [Full numerical result](../results/phase172_metacognitive_null.json)
