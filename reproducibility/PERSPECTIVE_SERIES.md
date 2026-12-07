# Reproducing Phases 98–147

Download the following public research files into one directory. Preserve spelling and spaces. This analysis publishes aggregate numerical outputs. Raw recordings and event-level features stay in the local data directory.

| Phases | Local input names and source |
|---|---|
| 98–105 | [data1.zip](https://osf.io/download/38vp6/), [data2.zip](https://osf.io/download/nvjbg/), [data.zip](https://osf.io/download/6t3p9/), from the three experiments of Skóra et al. |
| 106–113, 147 | [KieferKammer_ObjectiveSubjectiveAwareness_raw_data.zip](https://osf.io/download/3uxhz/) and [KieferKammer_ObjectiveSubjectiveAwareness.csv](https://osf.io/download/n68vu/), Kiefer, Frühauf and Kammer. |
| 114–120 | [DATA _Phenomenological_control.zip](https://osf.io/download/q39kw/), Lush et al. The file has one space after DATA. |
| 121–129 | [DREAM version 10](https://doi.org/10.26180/22133105.v10), files `Datasets.csv` and `Data records.csv`. |
| 129–136 | Save the [Zhang and Wamsley archive](https://doi.org/10.6084/m9.figshare.22226692.v1) as `zhang.zip` and the [Oudiette/Lacaux archive](https://doi.org/10.6084/m9.figshare.22210684.v1) as `oudiette.zip`. |
| 137–146 | Published counts and model summaries are transcribed in each script. Each report links the original source. Phase 147 uses the Phase 107 and 142 calculations. |

From the repository root run the following with Python 3.12. Versions used here were Python 3.12, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0 and scikit-learn 1.8.0.

```sh
python -m pip install numpy==2.3.5 pandas==2.2.3 scipy==1.17.0 scikit-learn==1.8.0
python reproducibility/verify_perspective_series.py /path/to/downloads
```

The verifier rebuilds the EEG features from the checksum-verified source ZIPs, runs all 50 calculations and compares every numerical output to the committed JSON using a small floating-point tolerance. Each report also gives its individual entry point. The EEG feature file uses anonymized within-study IDs and the source case key for joins.

## Evidence and uncertainty

Raw-data reanalyses use observable choices, ratings, recall, behavior or scalp activity. The clinical phases check published aggregates. Multiple phases share participants. The descriptive 95% intervals are percentile resamples of observers unless a report specifies a different unit. They do not adjust for multiple analyses or fully account for dependence induced by shared training folds. The series was exploratory. Cross-laboratory generalization exchanges the two full cohorts with no test-set optimization. Reproducing the calculations verifies the output for these sources. Independent replication requires additional observations.
