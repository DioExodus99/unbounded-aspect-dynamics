# Phase 228 — Can changing only the visible syllable change what listeners say they heard?

Can changing only the visible syllable change what listeners say they heard?

Compare the same spoken /ba/ syllable set with a visible /ga/ and a visible /ba/. Score typed responses beginning d, t or th. Compute both rates and their paired difference.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Talker 1 listeners | 19 | — | — |
| Talker 1 scored trials across all conditions | 6156 | — | — |
| Talker 1 d/t/th with ga mouth | 0.3076 | 19 | 0.1649 to 0.4667 |
| Talker 1 d/t/th with ba mouth | 0.01053 | 19 | 0 to 0.02105 |
| Talker 1 paired difference | 0.2971 | 19 | 0.1602 to 0.4491 |
| Talker 2 listeners | 9 | — | — |
| Talker 2 scored trials across all conditions | 3564 | — | — |
| Talker 2 d/t/th with ga mouth | 0.6204 | 9 | 0.4722 to 0.7778 |
| Talker 2 d/t/th with ba mouth | 0.06173 | 9 | 0.02778 to 0.1019 |
| Talker 2 paired difference | 0.5586 | 9 | 0.3981 to 0.7315 |

A positive difference shows that the visual manipulation changed reports of the heard syllable. It supplies a concrete test of a sound-only account of those reports.

The listeners were awake throughout. A change in reported content cannot identify the mechanism enabling awareness.

[Gonzales et al., methods and original analyses](https://pmc.ncbi.nlm.nih.gov/articles/PMC8046930/) · [Talker 1 logs](https://doi.org/10.6084/m9.figshare.11868150.v1) · [Talker 2 logs](https://doi.org/10.6084/m9.figshare.11868357.v1). Require one complete run of each block per listener, discard interrupted attempts, and give listeners equal weight. This retains 19/19 and 9/12 listeners, respectively. Intervals are descriptive participant bootstraps. Both experiments came from the same team.

Run `python reproducibility/phase228_mouth_changes_sound.py /path/to/data`. [Calculation](../reproducibility/phase228_mouth_changes_sound.py) · [Full numerical result](../results/phase228_mouth_changes_sound.json)
