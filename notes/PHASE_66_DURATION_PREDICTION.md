# Phase 66 — Did duration help predict a new person's report?

I held out one participant at a time and predicted whether that person would report an experience. Each comparison used identical folds, gave each person equal weight in fitting and scoring, and used the fixed logistic penalty from Phase 61. With only two no-experience recordings, small changes in error have little precision. The simplest forecast uses the training participants' weighted report rate.

| Inputs | Person-averaged Brier error |
|---|---:|
| Training report rate alone | 0.189413 |
| Longest duration alone | 0.189761 |
| Count of responding areas | 0.189737 |
| Count and duration | 0.190081 |
| Count, area identity and order | 0.195764 |
| Count, area identity, order and duration | 0.196106 |

A lower error is better. Duration increased error slightly in both nested comparisons. Expressed in the project's dual numerical notation, the reductions in error were $[-0.000345\mid-0.000342]$. The first coordinate adds duration to count and the second adds duration to count, identity and order. The empirical report rate also outperformed all five EEG models on this small cohort. The scores do not resolve whether duration measured accurately and closer to awakening would help.

[Full precision errors](../results/phase66_prediction.json) · [Scoring code](../reproducibility/phase66_prediction.py) · [Duration inputs](PHASE_62_RESPONSE_DURATION.md)
