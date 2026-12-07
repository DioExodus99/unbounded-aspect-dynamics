# Phase 141 — Can central thalamic stimulation change behavior within the same person?

Does a reversible intervention give stronger causal leverage on responsiveness than a resting brain scan?

Published aggregate reanalysis. In a six-month blinded crossover in one chronically minimally conscious person, compare penalized model fit with time alone versus time plus a stimulation indicator. Lower deviance information criterion (DIC) means better relative fit. Use only the human rows of the published follow-up analysis.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Independent people in these three comparisons | 1 | — | — |
| DIC reduction after adding stimulation, oral feeding | 19 | — | — |
| DIC reduction after adding stimulation, limb movement | 8 | — | — |
| DIC reduction after adding stimulation, arousal | 5 | — | — |

Including stimulation improved fit on all three behavioral measures. The original study observed gains during stimulation. This supports a contribution of central thalamic circuitry to behavior in this individual.

The participant already had signs of consciousness. Behavior can improve through arousal or motor pathways without showing the onset of a first-person perspective. The three outcomes share one person and carryover is possible.

[Schiff et al., crossover](https://doi.org/10.1038/nature06041) · [Published follow-up, Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2743761/)

Run `python reproducibility/phase141_thalamus_crossover.py /path/to/data`. [Calculation](../reproducibility/phase141_thalamus_crossover.py) · [Full numerical result](../results/phase141_thalamus_crossover.json)
