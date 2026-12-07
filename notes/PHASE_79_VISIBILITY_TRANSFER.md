# Phase 79 — Does a visibility pattern survive a change of task?

We asked whether a classifier trained to distinguish lightly from strongly masked drawings still worked when the same person changed what they were doing. We read the authors’ archived within-person fMRI decoding accuracies and averaged them over the 20 people. Each person contributed one score per region and comparison. The paper’s detailed methods describe 18 run-by-condition brain patterns per task for each person. These are aggregated condition patterns. This analysis recomputes the participant summaries from the released scores. [Original methods, Figures 5 and S4B](https://doi.org/10.1016/j.cub.2022.07.068) · [Source data](https://osf.io/8zg6b/)

| Brain region | Within report | Within no-report | Train report → test no-report | Train no-report → test report |
|---|---:|---:|---:|---:|
| Frontal | 92.2% | 65.8% | 55.3% | 55.3% |
| Parietal | 88.6% | 86.4% | 73.9% | 78.1% |
| Occipital | 93.6% | 96.9% | 93.3% | 91.9% |
| Ventral temporal | 93.3% | 95.0% | 89.2% | 89.7% |

Chance is 50%. Some posterior patterns distinguished masking conditions across both instructions. The mean frontal response in Phase 78 was near zero without target report, yet its spatial pattern still carried information within that task. Frontal transfer was much weaker in both directions. The published two-sided frontal transfer tests yielded p = .07 and .17. Our descriptive participant-bootstrap intervals appear in the output and use a different uncertainty procedure.

The target labels are physical visibility conditions. Mask timing, sensory processing and attention can carry information even without an overt response. Transfer is across tasks **within people**. These percentages do not establish how accurately an individual’s private experience can be inferred on a single trial or in a new person. [Code](../reproducibility/phase79_visibility_transfer.py) · [Results](../results/phase79_visibility_transfer.json)
