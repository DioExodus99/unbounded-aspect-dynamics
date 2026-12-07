# Phase 78 — What changes when people have to report seeing an image?

Twenty awake participants viewed masked drawings. In nine runs they counted intermittent green disks and made no response to the drawings. After a surprise memory test, they completed nine runs reporting animals and objects. The investigators varied masking strength in both tasks and also presented corresponding masks without drawings. We used each participant’s released, blank-corrected fMRI measurements from four independently localized sets of brain voxels. [Original study and methods](https://doi.org/10.1016/j.cub.2022.07.068) · [Participant summaries](https://osf.io/8zg6b/)

| Brain region | Visible minus strongly masked, report | Same contrast, no target report | Paired report difference (95% interval) |
|---|---:|---:|---:|
| Frontal | .292 | .012 | .281 (.177 to .392) |
| Parietal | .631 | .263 | .367 (.229 to .514) |
| Occipital | .896 | .765 | .131 (−.029 to .270) |
| Ventral temporal | .383 | .287 | .096 (.036 to .158) |

Values are differences in the fitted fMRI signal, in the archive’s beta units. Each row uses the same 20 people in both tasks. We computed the difference within each person before calculating its mean and a descriptive 10,000-resample participant interval. The average frontal visibility effect without target report was .012 (−.045 to .068). The occipital effect persisted at .765 (.613 to .938).

Counting disks removed the overt target report while retaining an active task. Pretarget attention, target relevance, button use, stimulus set and fixed task order can contribute to the differences. Drawings were counterbalanced across people. The surprise memory test supports visibility at the group level, while each no-report trial’s experience remains unknown. A region’s average response can also conceal information in its spatial pattern. [Code](../reproducibility/phase78_report_amplitude.py) · [Results](../results/phase78_report_amplitude.json)
