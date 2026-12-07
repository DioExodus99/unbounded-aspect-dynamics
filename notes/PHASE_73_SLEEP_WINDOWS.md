# Phase 73 — Does a sleeper respond more often when someone actually speaks?

We compared scored facial responses in cued and silent windows of the same person's stage-N2 nap. Türker and colleagues alternated periods with and without spoken words or pseudowords. Their code treated repeated frowns or smiles as responses. We used the released behavioral stage and response codes and discarded windows marked with micro-arousal. This analysis asks about responsiveness to an external event. A silent window provides no direct account of the sleeper's experience. [Study](https://doi.org/10.1038/s41593-023-01449-7) · [Authors' data and codebooks](https://osf.io/gbtjd/)

| Cohort | Cued responses/windows | Silent responses/windows | Mean within-person difference, percentage points (95% bootstrap interval) |
|---|---:|---:|---:|
| Healthy | 85/1,741 | 38/1,847 | +1.59 (−1.21 to +3.94), 21 people |
| Narcolepsy | 439/2,166 | 50/2,247 | +15.79 (+11.01 to +21.04), 26 people |

The narcolepsy cohort showed a clear excess of responses during spoken windows. The healthy cohort estimate was smaller and its interval included zero. Counts pool opportunities. The difference gives each person equal weight after calculating their cued and silent rates. The percentile intervals resample people 10,000 times. Consecutive windows belong to alternating blocks and cannot be counted as independent participants.

For Phases 73–75 use the two Data_behavior CSVs and, where needed, the two Trial_information CSVs from the authors' Behavioral_data folder. The public healthy table contains 22 IDs, while the paper describes one technical exclusion. We retained eligible public rows and did not infer that person's identity. This is a secondary analysis of the released tables. To reproduce, run the linked script with the directory containing the named files. Each input is checked against its source SHA-256. [Code](../reproducibility/phase73_sleep_windows.py) · [Results](../results/phase73_sleep_windows.json)
