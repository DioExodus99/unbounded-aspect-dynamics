# Phase 106 — Can a correct decision accompany the lowest visibility rating?

How often does a person choose the correct interval when they give the minimum visibility rating?

Use the 20 participants retained in the published threshold table. Parse scored two-interval responses from the original logs and separate word detection (a) from case discrimination (c). Average trials within person first.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Fraction correct at minimum visibility, task a | 0.539 | 20 | 0.482 to 0.5855 |
| Fraction correct at minimum visibility, task c | 0.465 | 20 | 0.4332 to 0.4964 |
| Two-interval chance level | 0.5 | — | — |
| Eligible scored trials | 1367 | — | — |

Two-choice guessing can produce correct answers. The meaningful comparison is the accuracy distribution against 0.5.

Conditioning on the lowest rating selects trials after the fact. Accuracy above chance on these trials alone cannot establish unconscious perception.

[Kiefer, Frühauf and Kammer, original article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10547206/) · [Original files](https://osf.io/bgezw/)

Run `python reproducibility/phase106_lowest_visibility.py /path/to/data`. [Calculation](../reproducibility/phase106_lowest_visibility.py) · [Full numerical result](../results/phase106_lowest_visibility.json)
