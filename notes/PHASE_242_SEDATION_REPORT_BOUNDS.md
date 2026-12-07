# Phase 242 — How do missing reports and mistaken recollection change the sedation inference?

How do missing reports and mistaken recollection change the sedation inference?

Use the original 52 attempt counts. For the lower bound assign all missing and negative reports to no experience and allow 0, 3 or 6 positive recollections to be mistaken. For the upper bound vary whether an explicit no is reliable.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Attempted awakenings | 52 | — | — |
| Uninformative attempts | 23 | — | — |
| Lower experienced fraction with at most 0 false affirmations | 0.4615 | — | — |
| Lower experienced fraction with at most 3 false affirmations | 0.4038 | — | — |
| Lower experienced fraction with at most 6 false affirmations | 0.3462 | — | — |
| Upper fraction if every explicit no is accurate | 0.9038 | — | — |
| Upper fraction if negative and missing reports can reflect forgetting | 1 | — | — |

Reconstruction and forgetting alter the two bounds in different directions. A sedation label alone cannot yield the number of experienced episodes.

These are logical bounds over attempts in the sample. Repeated awakenings belong to the same people. The error counts are hypothetical.

[Bajwa et al., repeated awakening under propofol](https://doi.org/10.1038/s41598-025-12695-z).

Run `python reproducibility/phase242_sedation_report_bounds.py /path/to/data`. [Calculation](../reproducibility/phase242_sedation_report_bounds.py) · [Full numerical result](../results/phase242_sedation_report_bounds.json)
