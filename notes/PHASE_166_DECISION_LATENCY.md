# Phase 166 — Does elapsed decision time contain information within a confidence level?

Does elapsed decision time contain information within a confidence level?

Split response latencies at each person’s median within each reported confidence category, then pair accuracy rates.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Fast minus slower accuracy at the same confidence | 0.0821 | 24 | 0.04243 to 0.1205 |

Residual variation with decision time checks whether the confidence rating exhausts accessible evidence about accuracy.

A response deadline and motion fluctuations can both affect this conditional comparison.

[Confidence Database and coding scheme](https://pmc.ncbi.nlm.nih.gov/articles/PMC7565481/) · [Gherman and Philiastides, motion](https://doi.org/10.7554/eLife.38293) · [Faivre et al., sensory discrimination](https://doi.org/10.1523/JNEUROSCI.0322-17.2017) · [Adler and Ma, category decisions](https://doi.org/10.1371/journal.pcbi.1006572). Confidence concerns being correct. It is distinct from a direct question about phenomenal visibility.

Run `python reproducibility/phase166_decision_latency.py /path/to/data`. [Calculation](../reproducibility/phase166_decision_latency.py) · [Full numerical result](../results/phase166_decision_latency.json)
