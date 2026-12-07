# Phase 138 — How does arousability select whose experience enters an interview?

Can two drugs change the chance that investigators get to ask about an experience at all?

Published aggregate reanalysis. Use first loss-of-responsiveness arousals from Radek et al. Compute arousability separately by drug. Keep the positive fraction across all 93 interviews separate from this first-attempt calculation.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| First-attempt arousable, dexmedetomidine | 0.7826 | — | — |
| First-attempt arousable, propofol | 0.4167 | — | — |
| Absolute difference in first-attempt interview opportunity | 0.3659 | — | — |
| All interviews across repeated stages | 93 | — | — |
| Fraction with experiences, rounded by authors | 0.84 | — | — |

Interview opportunity differed by drug. Many completed interviews included experiences attributed to the unresponsive period.

The first-attempt rate and all-interview rate have different denominators. The latter cannot be applied unchanged to people who could not be interviewed.

[Radek et al., primary study](https://pubmed.ncbi.nlm.nih.gov/29935581/)

Run `python reproducibility/phase138_anesthetic_selection.py /path/to/data`. [Calculation](../reproducibility/phase138_anesthetic_selection.py) · [Full numerical result](../results/phase138_anesthetic_selection.json)
