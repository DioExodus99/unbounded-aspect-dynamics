# Phase 69 — Did the timing of ongoing alpha activity predict recall at home?

I analyzed the final 30 seconds before natural awakenings scored as N2 in the Language of Dreams (LODE) study. This tests a different observable from the pulse experiment. For each second I measured the fraction of 4–25 Hz EEG power in the 8–12 Hz alpha band along the left frontal–occipital lead (Fp1–O1). The timing feature is the correlation between successive seconds of log alpha fraction. A high value means that seconds with a high fraction tend to be followed by similar seconds. This does not measure pulse-locked duration, the direction of signal travel or the duration of a dream.

The file list contained 118 N2 awakenings out of 190. I omitted 11 with intermediate reports, nine with more than 20% of the recording marked as artifact, then 31 with the chosen lead marked bad. The analysis used **67 awakenings from 25 people**, including 44 reports of recalled content and 23 reports of no experience. Only seven people contributed both labels after screening. The home protocol allowed variable delays before reports, and the artifact proportion applies to the entire recording.

| Forecast for a held-out person | Person-averaged Brier error | Mean within-person AUC among seven people with both labels |
|---|---:|---:|
| Training participants' report rate | 0.2484 | 0.500 |
| Mean log alpha fraction | 0.2645 | 0.417 |
| Mean plus successive-second correlation | 0.2690 | 0.452 |

Adding timing raised probability error by 0.0045. The timing model improved the within-person ranking slightly over mean alpha alone but remained below 0.5. Brier error was the criterion for comparing probabilities. AUC asks whether recalled-content awakenings ranked higher than no-experience awakenings. Both evaluate later reports. The report-rate forecast had the lowest error.

For each training fold, each person had total weight one. I standardized the features in the training fold and fitted ridge logistic regression with C = 1. The 30 nonoverlapping one-second spectra use a Hann window after removing the mean of each second. The score averages each person's mean error equally. The companion script reads the EDF voltages and does not require access to dream-report transcripts.

[LODE data by Elce, Bergamo, Avvenuti, Bellesi and Bernardi](https://doi.org/10.6084/m9.figshare.22147085.v1) · [Per-record features and results](../results/phase69_sleep_recall.json) · [Code](../reproducibility/phase69_sleep_recall.py). Run the script with the release's Records.csv and Data.zip, in that order. Phases 69 and 70 used MNE 1.13.2, NumPy 2.3.5 and scikit-learn 1.8.0.
