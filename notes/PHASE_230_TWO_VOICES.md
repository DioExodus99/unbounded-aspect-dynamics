# Phase 230 — Does a competing voice alter identification without a speaking face?

Does a competing voice alter identification without a speaking face?

Use sound-only trials. Compare identification in the /b,p/ family when two recordings of /ba/ overlap and when a /ba/ and /ga/ overlap.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Talker 1 b/p for two ba voices | 0.8498 | 19 | 0.7445 to 0.9394 |
| Talker 1 b/p for superimposed ba and ga | 0.001949 | 19 | 0 to 0.005848 |
| Talker 1 paired difference, two ba minus ba+ga | 0.8478 | 19 | 0.7425 to 0.9357 |
| Talker 2 b/p for two ba voices | 0.5463 | 9 | 0.4166 to 0.6698 |
| Talker 2 b/p for superimposed ba and ga | 0 | 9 | 0 to 0 |
| Talker 2 paired difference, two ba minus ba+ga | 0.5463 | 9 | 0.4166 to 0.6698 |

The competing voice is a positive control for redistribution of answers without a visual signal.

These are two superimposed recordings in both conditions. There is no matched clean single-voice trial.

[Gonzales et al., methods and original analyses](https://pmc.ncbi.nlm.nih.gov/articles/PMC8046930/) · [Talker 1 logs](https://doi.org/10.6084/m9.figshare.11868150.v1) · [Talker 2 logs](https://doi.org/10.6084/m9.figshare.11868357.v1). Require one complete run of each block per listener, discard interrupted attempts, and give listeners equal weight. This retains 19/19 and 9/12 listeners, respectively. Intervals are descriptive participant bootstraps. Both experiments came from the same team.

Run `python reproducibility/phase230_two_voices.py /path/to/data`. [Calculation](../reproducibility/phase230_two_voices.py) · [Full numerical result](../results/phase230_two_voices.json)
