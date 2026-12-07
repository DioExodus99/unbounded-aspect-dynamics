# Phase 233 — Does stricter scoring erase the shift in reported syllable?

Does stricter scoring erase the shift in reported syllable?

Split the primary d/t/th response family into two disjoint outcomes. Recalculate the within-listener mouth contrast separately for each.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Talker 1 ga-minus-ba, d only | 0.08304 | 19 | 0.03158 to 0.1544 |
| Talker 1 ga-minus-ba, t or th | 0.214 | 19 | 0.08421 to 0.358 |
| Talker 2 ga-minus-ba, d only | 0.1296 | 9 | 0.06173 to 0.1944 |
| Talker 2 ga-minus-ba, t or th | 0.429 | 9 | 0.2747 to 0.5895 |

This reveals how much of the original effect survives when only a typed d counts. The two disjoint differences sum to the primary difference.

Spelling is a proxy for perceptual labeling. The reclassification does not establish what the experience felt like.

[Gonzales et al., methods and original analyses](https://pmc.ncbi.nlm.nih.gov/articles/PMC8046930/) · [Talker 1 logs](https://doi.org/10.6084/m9.figshare.11868150.v1) · [Talker 2 logs](https://doi.org/10.6084/m9.figshare.11868357.v1). Require one complete run of each block per listener, discard interrupted attempts, and give listeners equal weight. This retains 19/19 and 9/12 listeners, respectively. Intervals are descriptive participant bootstraps. Both experiments came from the same team.

Run `python reproducibility/phase233_response_coding.py /path/to/data`. [Calculation](../reproducibility/phase233_response_coding.py) · [Full numerical result](../results/phase233_response_coding.json)
