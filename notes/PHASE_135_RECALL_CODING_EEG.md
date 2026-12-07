# Phase 135 — Does forgetting the content change the apparent signal contrast?

Can two defensible coding rules answer different questions of the very same EEG files?

Use original Oudiette responses. Treat code 1 first as affirmative experience, then as absent recalled detail. Compare matched person-stage contrasts for each definition and count cells covering all three categories.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Code 0, no experience | 7 | — | — |
| Code 1, without recall | 14 | — | — |
| Code 2, with content | 214 | — | — |
| O1 slow fraction for any affirmation minus no experience | -0.06354 | 6 | -0.2289 to 0.0699 |
| O1 slow fraction for recalled contents minus all other valid reports | -0.08159 | 13 | -0.1728 to 0.01483 |
| Person-stage cells containing all three codes | 1 | — | — |

Which comparison can be made depends on which responses are counted together. Sparse cells can change the eligible people as well as the outcome.

Only seven explicit no-experience reports exist in this archive, with still fewer matched contrasts. Apparent neural differences are especially unstable.

[Zhang and Wamsley recordings](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux recordings](https://doi.org/10.6084/m9.figshare.22210684.v1) · [DREAM metadata v10](https://doi.org/10.26180/22133105.v10). Download the archives as `zhang.zip` and `oudiette.zip`. Run [the preparation script](../reproducibility/prepare_perspective_eeg.py) on that directory before the phase calculation. Only aggregate results are distributed here.

Run `python reproducibility/phase135_recall_coding_eeg.py /path/to/data`. [Calculation](../reproducibility/phase135_recall_coding_eeg.py) · [Full numerical result](../results/phase135_recall_coding_eeg.json)
