# Phase 157 — Can the order of later questions affect what is recoverable?

Can the order of later questions affect what is recoverable?

Compare accuracy for a given feature when its follow-up question was first versus last in the original randomized ordering.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| color: first minus last accuracy | 0.04032 | — | — |
| location: first minus last accuracy | -0.02857 | — | — |
| shape: first minus last accuracy | 0.02869 | — | — |

A difference would reveal a contribution from the reporting sequence after the display.

A later question differs in both delay and intervening retrieval. These are comparisons between people.

[Nartker, Egeth, Firestone and Phillips, experiments and methods](https://doi.org/10.7554/eLife.100337.2) · [Original data archive](https://osf.io/download/9q34z/). One critical response per participant. Intervals on proportions use the Wilson method. Forced-choice performance and noticing are separate behavioral outcomes.

Run `python reproducibility/phase157_question_order.py /path/to/data`. [Calculation](../reproducibility/phase157_question_order.py) · [Full numerical result](../results/phase157_question_order.json)
