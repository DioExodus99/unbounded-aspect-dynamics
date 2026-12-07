# Phase 168 — Can a single numerical confidence rating be read as a calibrated probability?

Can a single numerical confidence rating be read as a calibrated probability?

Test a proposed mapping from each task’s normalized rating to probability, with endpoints .5 and 1. Compare predicted and observed proportions within participant.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| motion predicted minus observed correct fraction | 0.01502 | 24 | -0.009176 to 0.03889 |
| energy predicted minus observed correct fraction | 0.07711 | 56 | 0.06124 to 0.09251 |
| category predicted minus observed correct fraction | 0.03109 | 11 | -0.0134 to 0.08061 |

Departures quantify the cost of equating an ordinal or slider report with an externally fixed probability.

Participants were not instructed to report this probability. A small mean error can hide opposite errors across rating levels.

[Confidence Database and coding scheme](https://pmc.ncbi.nlm.nih.gov/articles/PMC7565481/) · [Gherman and Philiastides, motion](https://doi.org/10.7554/eLife.38293) · [Faivre et al., sensory discrimination](https://doi.org/10.1523/JNEUROSCI.0322-17.2017) · [Adler and Ma, category decisions](https://doi.org/10.1371/journal.pcbi.1006572). Confidence concerns being correct. It is distinct from a direct question about phenomenal visibility.

Run `python reproducibility/phase168_confidence_calibration.py /path/to/data`. [Calculation](../reproducibility/phase168_confidence_calibration.py) · [Full numerical result](../results/phase168_confidence_calibration.json)
