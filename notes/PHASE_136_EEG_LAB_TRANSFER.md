# Phase 136 — Do two EEG features generalize across laboratories?

Can the same measurements improve report predictions when both people and laboratory change?

Train on all eligible people in one archive and test the other, reversing direction. Use only stages observed in training, original report codes, common O1 and eye sites, and the nested models from Phase 133. Target is any recalled content.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| zhang to oudiette, Brier gain | -0.02447 | 62 | -0.03566 to -0.01423 |
| zhang to oudiette, eligible reports | 235 | — | — |
| oudiette to zhang, Brier gain | 0.0007788 | 28 | -0.008583 to 0.01052 |
| oudiette to zhang, eligible reports | 277 | — | — |

Directional scores expose asymmetry: a portable improvement should survive changes in both laboratory and sample.

The experiments differ in reference hardware, filtering, prevalence and questioning. The control features cannot remove all artifacts. Predictions of later recall are not a detector of capacity.

[Zhang and Wamsley recordings](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux recordings](https://doi.org/10.6084/m9.figshare.22210684.v1) · [DREAM metadata v10](https://doi.org/10.26180/22133105.v10). Download the archives as `zhang.zip` and `oudiette.zip`. Run [the preparation script](../reproducibility/prepare_perspective_eeg.py) on that directory before the phase calculation. Only aggregate results are distributed here.

Run `python reproducibility/phase136_eeg_lab_transfer.py /path/to/data`. [Calculation](../reproducibility/phase136_eeg_lab_transfer.py) · [Full numerical result](../results/phase136_eeg_lab_transfer.json)
