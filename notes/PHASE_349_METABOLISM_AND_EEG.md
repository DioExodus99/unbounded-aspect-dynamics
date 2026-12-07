# Phase 349 — Do glucose uptake and EEG together tell us more about responsiveness?

In [Phase 348](PHASE_348_ENERGY_TIMING.md) we could compare changes in neuronal ATP and electrical activity as mice fell asleep. Here we ask a related human question. Once we know a patient's brain glucose uptake, does their EEG score add information about signs of awareness observed at the bedside?

Hermann and colleagues released data from 64 patients. We used the 57 whose best Coma Recovery Scale–Revised examination classified them as minimally conscious (MCS) or in unresponsive wakefulness syndrome (UWS). Seven had already emerged from MCS. Five of the remaining patients lacked a paired EEG prediction, leaving 31 people with MCS and 21 with UWS. FDG-PET supplied a glucose-uptake index for the better-preserved hemisphere. The second measure came from a multi-feature EEG classifier trained on a separate cohort. [Original study](https://doi.org/10.1016/j.nicl.2021.102601)

## Which people did the two signals pick up?

| Rule for a positive result | Positive among 31 classified MCS | Positive among 21 classified UWS |
|---|---:|---:|
| Glucose-uptake index above threshold | 25 | 5 |
| EEG classified as MCS | 18 | 4 |
| Either measure positive | 29 | 7 |
| Both measures positive | 14 | 2 |

Allowing either signal picked up four additional MCS cases compared with glucose uptake alone, alongside two additional positive results in the UWS group. Requiring both signals to be positive missed 17 of the 31 MCS cases. A bedside examination can miss awareness, so a positive result in the UWS group has more than one possible explanation. The rule uses the published external PET cutoff (>3.18) and the released EEG class (equivalent here to score ≥0.50). One PET value was exactly 3.18 in the released file. Using ≥3.18 raises the PET-only MCS count to 26 and the both-positive count to 15. The either-positive counts stay the same.

## Did the strength of one signal change the value of the other?

We predicted the bedside classification from the continuous scores. We compared a model adding the two scores on the log-odds scale with another that also multiplies their standardized values. The product lets the association of EEG with the outcome vary depending on glucose uptake. Scores below are held-out mean squared probability errors (Brier scores, lower is better).

| Model | All 52 with scores | 41 also marked successful EEG preprocessing |
|---|---:|---:|
| PET only | 0.1723 | 0.1904 |
| EEG only | 0.1965 | 0.2044 |
| PET + EEG | 0.1688 | 0.1914 |
| PET + EEG + their product | 0.1609 | 0.1892 |
| PET + EEG, allowing each its own quadratic curve | 0.1782 | 0.2015 |
| Same curved model + their product | 0.1688 | 0.1987 |

The product reduced error by 0.0079 in the full comparison and by 0.0022 after restricting to the 41 records with a positive preprocessing flag. Allowing curvature in each score gave the same direction for the product comparison. The supplement supplies predictions for 11 individuals marked “No” under successful preprocessing. We kept them in the score-availability analysis and repeated the calculation with them excluded. The smaller gain in this subset tempers the result. This is an exploratory comparison in one cohort with small counts and no independent replication of the joint model.

Every model used the same stratified five-fold splits, repeated ten times with seeds 349–358. Each patient contributed once as held out per repeat. Centering and scaling used only the training fold. The logistic models used the same fixed L2 regularization (C = 1). The JSON gives the range over splits. Repeat runs reuse the same people and cannot provide an independent-sample uncertainty interval.

## What can this tell us about experience?

The two measurements provide partly complementary information about observable responsiveness. **The PET and EEG were separated by a median of one day, with a range of 1–27 days.** Their statistical interaction cannot establish that cells and fuel use were synchronized in real time. PET glucose uptake integrates tracer accumulation, and this EEG score summarizes many electrical features. Neither directly measures a person's experience or an individual neuron's ATP.

A separate published study acquired EEG, FDG-PET and fMRI together in 20 patients. It reported higher occipital glucose metabolism in the minimally conscious group. That study provides a simultaneous acquisition precedent. The more discriminating test would record electrical activity and a metabolic measure in the same person across repeated occasions when they can report an experience, such as seeing or missing an identical faint stimulus. The comparison should match attention, response requirements and overall activity, account for the metabolic signal's slower time resolution, and ask whether its timing adds information about held-out reports. [Simultaneous human study](https://pubmed.ncbi.nlm.nih.gov/28819796/)

## Reproduce

Extract mmc2.csv from [the authors' supplement](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7921007/supplementaryFiles). From the repository root with Python 3.11+, NumPy, pandas and scikit-learn installed, run the command below. The script verifies the input file hash and outputs aggregates. Tested versions were NumPy 2.3.5, pandas 2.2.3 and scikit-learn 1.8.0.

```sh
python reproducibility/phase349_metabolism_and_eeg.py /path/to/extracted/files
```

[Calculation](../reproducibility/phase349_metabolism_and_eeg.py) · [Aggregate results and sensitivity checks](../results/phase349_metabolism_and_eeg.json)
