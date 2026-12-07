# Phase 201 — Does the spatial pattern generalize from anesthesia to chronic brain injury?

Does the spatial pattern generalize from anesthesia to chronic brain injury?

Compare Fig. 4’s acute drug contrast with its disorder-of-consciousness contrast region by region.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Anesthesia vs clinical map rank correlation | 0.5577 | — | — |
| Common nonzero regions | 410 | — | — |
| Same sign among common regions | 0.6854 | — | — |

This comparison tests generalization across causes of impaired responsiveness, while retaining spatial and sign disagreements.

Patients and anesthetized volunteers have different injuries, physiology and motion profiles. Parcelwise correspondence does not give diagnostic accuracy.

[Luppi et al., primary paper and Figure 2, 4 and 5 source spreadsheets](https://doi.org/10.7554/eLife.88173). These are author-derived, group-level fMRI maps. The curated HCP workspace and clinical integrated-information contrasts are distinct measurements. Nodes and edges are dependent.

Run `python reproducibility/phase201_workspace_etiology.py /path/to/data`. [Calculation](../reproducibility/phase201_workspace_etiology.py) · [Full numerical result](../results/phase201_workspace_etiology.json)
