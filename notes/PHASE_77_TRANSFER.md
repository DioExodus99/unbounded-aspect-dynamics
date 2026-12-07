# Phase 77 — Does the EEG result transfer between sleeper groups?

We froze each Phase 76 model after training on one cohort, then evaluated it in the other. Each new person supplied an unlabelled calibration half. Neither the fitted coefficients nor the training response rate used that person’s responses. The two groups come from one study and laboratory. The target remains a scored N2 motor reply. [Study](https://doi.org/10.1038/s41593-023-01449-7) · [Data](https://osf.io/gbtjd/)

| Train → test | Training-rate Brier score | Signed EEG | Signed + distance | Within-person AUC, signed + distance |
|---|---:|---:|---:|---:|
| Healthy → narcolepsy | .155801 | .155068 | .155065 | .524 (21 people) |
| Narcolepsy → healthy | .071603 | .071785 | .071753 | .496 (12 people) |

The added distance reduced the Brier score by .0000022 in the narcolepsy test set (person-bootstrap 95% interval −.000038 to +.000042) and .0000319 in the healthy test set (−.000211 to +.000288). Both estimates are compatible with zero benefit. The AUC measures how often a responder trial outranks a silent trial for the same person, averaged only over people who had both outcomes. Chance is .5. The bootstrap holds the trained model fixed and resamples test people. Changes in base rates, sparse responses and the limited marker set constrain the comparison. An unusual pre-cue EEG value cannot adjudicate whether a silent sleeper experienced anything. [Code](../reproducibility/phase77_transfer.py) · [Results](../results/phase77_transfer.json)
