# Phase 241 — Could a small false-positive rate account for every covert command response?

Could a small false-positive rate account for every covert command response?

Use 60 task-positive results among 241 people with no observable command response. If true-capacity sensitivity can reach one and the expected false-positive rate among those lacking the capacity is at most f, q cannot exceed p+(1−p)f. Solve for p.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Observed positive fraction | 0.249 | — | — |
| False-positive rate needed if all lacked task capacity | 0.249 | — | — |
| Lower capacity fraction if false positives at most 1% | 0.2414 | — | — |
| Lower capacity fraction if false positives at most 5% | 0.2094 | — | — |
| Lower capacity fraction if false positives at most 10% | 0.1655 | — | — |

The bound states exactly what an entirely false-positive explanation would require at the observed rate. It concerns the capacity tested by a command.

This is a plug-in sensitivity calculation treating the observed fraction as its expectation. Error rates are hypothetical scenarios. Sampling error, clinical heterogeneity and the interpretation of a positive task response remain.

[Bodien et al., multicenter study](https://doi.org/10.1056/NEJMoa2400645).

Run `python reproducibility/phase241_covert_error_bound.py /path/to/data`. [Calculation](../reproducibility/phase241_covert_error_bound.py) · [Full numerical result](../results/phase241_covert_error_bound.json)
