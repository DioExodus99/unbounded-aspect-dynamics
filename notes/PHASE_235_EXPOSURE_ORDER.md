# Phase 235 — Does the visual effect require late exposure to the task?

Does the visual effect require late exposure to the task?

Compare the first and last mixed blocks within listeners who encountered both facial conditions. Block differences exclude missing cells automatically.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Talker 1 first mixed block, ga-minus-ba | 0.257 | 19 | 0.09649 to 0.4456 |
| Talker 1 last mixed block, ga-minus-ba | 0.25 | 13 | 0.09599 to 0.4167 |
| Talker 1 change in visual effect, paired eligible listeners | 0.02821 | 13 | -0.141 to 0.2129 |
| Talker 2 first mixed block, ga-minus-ba | 0.7009 | 9 | 0.563 to 0.8353 |
| Talker 2 last mixed block, ga-minus-ba | 0.4829 | 9 | 0.2769 to 0.6755 |
| Talker 2 change in visual effect, paired eligible listeners | -0.2181 | 9 | -0.3647 to -0.09627 |

A first-block effect can precede extensive task practice. The paired change checks whether it grows or fades during the session.

The silent task and brief practice came first. Passage of time, learning, fatigue and token selection remain confounded.

[Gonzales et al., methods and original analyses](https://pmc.ncbi.nlm.nih.gov/articles/PMC8046930/) · [Talker 1 logs](https://doi.org/10.6084/m9.figshare.11868150.v1) · [Talker 2 logs](https://doi.org/10.6084/m9.figshare.11868357.v1). Require one complete run of each block per listener, discard interrupted attempts, and give listeners equal weight. This retains 19/19 and 9/12 listeners, respectively. Intervals are descriptive participant bootstraps. Both experiments came from the same team.

Run `python reproducibility/phase235_exposure_order.py /path/to/data`. [Calculation](../reproducibility/phase235_exposure_order.py) · [Full numerical result](../results/phase235_exposure_order.json)
