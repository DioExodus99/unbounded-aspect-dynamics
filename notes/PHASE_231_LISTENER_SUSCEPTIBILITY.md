# Phase 231 — Does individual resistance to a competing voice predict the visual effect?

Does individual resistance to a competing voice predict the visual effect?

Correlate each listener’s retention of a b/p response to competing /ba+ga/ sounds with that listener’s change in d/t/th between the two face conditions. Estimate each talker separately. The ba+ga measure was constant for talker 2. Retain this result and also report a secondary correlation using the ba+da competing sound used in the original study.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Talker 1 listeners | 19 | — | — |
| Talker 1 ba+ga retention values observed | 2 | — | — |
| Talker 1 ba+ga rank correlation | -0.3278 | — | — |
| Talker 1 ba+da secondary rank correlation | -0.7747 | — | — |
| Talker 2 listeners | 9 | — | — |
| Talker 2 ba+ga retention values observed | 1 | — | — |
| Talker 2 ba+ga rank correlation | undefined (constant retention) | — | — |
| Talker 2 ba+da secondary rank correlation | -0.1559 | — | — |

This asks whether a shared listener trait accounts for some of the effect. Opposite or weak coefficients would challenge a portable one-parameter account.

Small samples, ties and finite trials make these exploratory rank correlations imprecise. The slope is not causal.

[Gonzales et al., methods and original analyses](https://pmc.ncbi.nlm.nih.gov/articles/PMC8046930/) · [Talker 1 logs](https://doi.org/10.6084/m9.figshare.11868150.v1) · [Talker 2 logs](https://doi.org/10.6084/m9.figshare.11868357.v1). Require one complete run of each block per listener, discard interrupted attempts, and give listeners equal weight. This retains 19/19 and 9/12 listeners, respectively. Intervals are descriptive participant bootstraps. Both experiments came from the same team.

Run `python reproducibility/phase231_listener_susceptibility.py /path/to/data`. [Calculation](../reproducibility/phase231_listener_susceptibility.py) · [Full numerical result](../results/phase231_listener_susceptibility.json)
