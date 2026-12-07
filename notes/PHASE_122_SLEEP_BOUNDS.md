# Phase 122 — How much do ambiguous reports change the apparent prevalence?

How much uncertainty is explicitly visible in the registry’s report categories?

Count affirmative experience with and without recall. Allocate unknown and pooled negative-or-without-recall rows to either extreme. Exclude set 2 from registry inferences because its original file and registry disagree on missing reports (see Phase 129).

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Case denominator outside set 2 | 2135 | — | — |
| Affirmative with or without details | 1541 | — | — |
| Ambiguous or unknown | 61 | — | — |
| Lower fraction if all ambiguous are negative | 0.7218 | — | — |
| Upper fraction if all ambiguous are affirmative | 0.7504 | — | — |

These bounds measure sensitivity to explicit ambiguity in recorded responses.

A remembered absence can still reflect forgetting, and some protocols never offered a without-recall category. These are bounds on coding, not bounds on consciousness itself.

[DREAM registry v10, data tables](https://doi.org/10.26180/22133105.v10) · [Database design and report definitions](https://pmc.ncbi.nlm.nih.gov/articles/PMC12350935/)

Run `python reproducibility/phase122_sleep_bounds.py /path/to/data`. [Calculation](../reproducibility/phase122_sleep_bounds.py) · [Full numerical result](../results/phase122_sleep_bounds.json)
