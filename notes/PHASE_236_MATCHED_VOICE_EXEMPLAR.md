# Phase 236 — Does the face effect persist with the exact acoustic exemplar held fixed?

Does the face effect persist with the exact acoustic exemplar held fixed?

Compare the two facial conditions separately for every numbered recording of the /ba/ voice within each listener. Average the paired differences over acoustic recordings and then listeners.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Talker 1 paired person-by-sound-token cells | 95 | — | — |
| Talker 1 exemplar-matched ga-minus-ba effect | 0.2982 | 19 | 0.1614 to 0.4491 |
| Talker 1 distinct acoustic tokens | 5 | — | — |
| Talker 2 paired person-by-sound-token cells | 54 | — | — |
| Talker 2 exemplar-matched ga-minus-ba effect | 0.5586 | 9 | 0.3981 to 0.7315 |
| Talker 2 distinct acoustic tokens | 6 | — | — |

This controls the identity of the recorded acoustic token. The mouth remains an effective manipulation if the difference persists.

The visual tokens and their audiovisual alignment differ by design. Decisions and response selection remain possible stages of the effect.

[Gonzales et al., methods and original analyses](https://pmc.ncbi.nlm.nih.gov/articles/PMC8046930/) · [Talker 1 logs](https://doi.org/10.6084/m9.figshare.11868150.v1) · [Talker 2 logs](https://doi.org/10.6084/m9.figshare.11868357.v1). Require one complete run of each block per listener, discard interrupted attempts, and give listeners equal weight. This retains 19/19 and 9/12 listeners, respectively. Intervals are descriptive participant bootstraps. Both experiments came from the same team.

Run `python reproducibility/phase236_matched_voice_exemplar.py /path/to/data`. [Calculation](../reproducibility/phase236_matched_voice_exemplar.py) · [Full numerical result](../results/phase236_matched_voice_exemplar.json)
