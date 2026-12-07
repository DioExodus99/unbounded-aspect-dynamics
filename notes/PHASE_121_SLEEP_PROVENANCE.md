# Phase 121 — Which sleep records can count as distinct observations?

How many separate observations are available before estimating anything about sleep and perspective?

Join the v10 case registry to its latest non-revoked amendment by study and amendment. Verify unique cases within person and study. This prevents repeated releases being counted as new awakenings.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Rows across amendments | 3646 | — | — |
| Latest active datasets listed | 20 | — | — |
| Latest active datasets with case rows | 19 | — | — |
| Distinct retained records | 2381 | — | — |
| Rows removed by version matching | 1265 | — | — |
| Distinct study-specific subject IDs | 469 | — | — |
| Retained records missing stage | 1 | — | — |

The difference quantifies how much a naïve concatenation would change the denominator. The latest listed amendment for set 13 has no matching rows in this release.

IDs are local to studies. The same individual could have participated in more than one study. The case table contains repeated measures.

[DREAM registry v10, data tables](https://doi.org/10.26180/22133105.v10) · [Database design and report definitions](https://pmc.ncbi.nlm.nih.gov/articles/PMC12350935/)

Run `python reproducibility/phase121_sleep_provenance.py /path/to/data`. [Calculation](../reproducibility/phase121_sleep_provenance.py) · [Full numerical result](../results/phase121_sleep_provenance.json)
