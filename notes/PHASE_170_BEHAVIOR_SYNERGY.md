# Phase 170 — Does a confidence-by-time interaction predict accuracy in new people?

Does a confidence-by-time interaction predict accuracy in new people?

Leave each person out. Compare a fixed additive logistic model using confidence and log decision time with the same model plus their product, standardized on training data.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Held-out Brier improvement from adding the interaction | 2.628e-05 | 24 | -0.0003635 to 0.0004425 |

A positive gain is evidence of useful nonadditivity for this behavioral endpoint beyond two useful main effects.

This interaction is defined on the log-odds scale. It cannot show that experience arises from neural synergy.

[Confidence Database and coding scheme](https://pmc.ncbi.nlm.nih.gov/articles/PMC7565481/) · [Gherman and Philiastides, motion](https://doi.org/10.7554/eLife.38293) · [Faivre et al., sensory discrimination](https://doi.org/10.1523/JNEUROSCI.0322-17.2017) · [Adler and Ma, category decisions](https://doi.org/10.1371/journal.pcbi.1006572). Confidence concerns being correct. It is distinct from a direct question about phenomenal visibility.

Run `python reproducibility/phase170_behavior_synergy.py /path/to/data`. [Calculation](../reproducibility/phase170_behavior_synergy.py) · [Full numerical result](../results/phase170_behavior_synergy.json)
