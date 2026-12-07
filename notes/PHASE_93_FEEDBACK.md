# Phase 93 — Feedback and feedforward signals during stable perception

When an individual maintained their more frequently reported interpretation, did the temporal cortex show more feedback toward occipital cortex? When maintaining the less preferred interpretation, was the reverse direction enriched? We used the source’s trial-label permutation ranks for pairwise Granger analysis. For each simultaneous temporal–occipital contact pair with finite ranks both ways, a rank >975 out of 1,000 flagged stronger influence during preferred trials, and <25 flagged stronger influence during nonpreferred trials. We subtracted the fraction flagged in the opposite direction within each person and averaged people. [Figure 4 and methods](https://doi.org/10.1038/s41467-021-26544-w)

| Image | Preferred interpretation: feedback excess | Nonpreferred interpretation: feedforward excess |
|---|---:|---:|
| Cube | +1.50 percentage points (bootstrap 95% interval +0.10 to +2.96) | +5.23 (+1.05 to +10.04) |
| Face–vase | +0.81 (−0.71 to +2.49) | +3.90 (−0.51 to +10.78) |

Nine people contributed 2,654 pairs. One supplied 54.9% of them. Pooling all pairs produced a face–vase feedforward excess of +16.35 points, compared with +3.90 when people counted equally. The direction measures excess flagged pairs and gives no physical flow speed. Granger analysis measures predictive timing under modeling assumptions. Common input, reference choice and coverage can influence it. Reused patients and electrode pairs are not independent replications.

Run `python reproducibility/phase93_feedback.py /path/to/data` from the repository root. [Calculation](../reproducibility/phase93_feedback.py) · [Numerical results](../results/phase93_feedback.json)
