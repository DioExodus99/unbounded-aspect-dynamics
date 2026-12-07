# Phase 127 — Can the same person give opposite reports in the same stage?

Does knowing the observer and their scored stage fully determine their next report?

Within a person and a stage, require at least two interpretable observations. Count cells with both a positive and a negative report. Average across eligible stages, then people.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| People with repeated observations within stage | 193 | — | — |
| Eligible person-stage cells | 323 | — | — |
| Fraction of repeated stages showing both reports, averaged by person | 0.3813 | 193 | 0.3251 to 0.4421 |

Mixed reports show what coarse sleep stage and observer identity leave unresolved.

Cells with more trials have more opportunity to vary. The measure does not demonstrate that the capacity to experience switched off.

[DREAM registry v10, data tables](https://doi.org/10.26180/22133105.v10) · [Database design and report definitions](https://pmc.ncbi.nlm.nih.gov/articles/PMC12350935/)

Run `python reproducibility/phase127_sleep_repeat.py /path/to/data`. [Calculation](../reproducibility/phase127_sleep_repeat.py) · [Full numerical result](../results/phase127_sleep_repeat.json)
