# Phase 237 — Can switching between the measured unimodal response rates explain the combined rate?

Can switching between the measured unimodal response rates explain the combined rate?

For each listener, take the larger of the d/t/th rates for silent /ga/ and two overlapping /ba/ recordings. Every convex mixture of those two rates is bounded above by that maximum. Subtract it from the audiovisual rate.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Talker 1 mean AV minus estimated mixture upper bound | -0.1009 | 19 | -0.2749 to 0.09028 |
| Talker 1 listeners above estimated upper bound | 5 | — | — |
| Talker 1 eligible listeners | 19 | — | — |
| Talker 2 mean AV minus estimated mixture upper bound | 0.1883 | 9 | 0.05864 to 0.3117 |
| Talker 2 listeners above estimated upper bound | 7 | — | — |
| Talker 2 eligible listeners | 9 | — | — |

The sign distinguishes whether averaged combined reports exceed this explicit proxy bound. The data can challenge a particular switching account even when a general mechanism remains open.

Control rates are estimated with finite trials. Seeing and hearing prompts differ; double /ba/ is a proxy for the absent single /ba/ control. Neither a positive nor a negative contrast identifies neural synergy.

[Gonzales et al., methods and original analyses](https://pmc.ncbi.nlm.nih.gov/articles/PMC8046930/) · [Talker 1 logs](https://doi.org/10.6084/m9.figshare.11868150.v1) · [Talker 2 logs](https://doi.org/10.6084/m9.figshare.11868357.v1). Require one complete run of each block per listener, discard interrupted attempts, and give listeners equal weight. This retains 19/19 and 9/12 listeners, respectively. Intervals are descriptive participant bootstraps. Both experiments came from the same team.

Run `python reproducibility/phase237_unimodal_mixture.py /path/to/data`. [Calculation](../reproducibility/phase237_unimodal_mixture.py) · [Full numerical result](../results/phase237_unimodal_mixture.json)
