# Phase 200 — Do the pre-anesthesia and recovery comparisons point to similar regions?

Do the pre-anesthesia and recovery comparisons point to similar regions?

Compare the separately released pre-induction versus deep and recovery versus deep maps in Fig. 4. Preserve the signs in the source files.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Spearman correlation between regional maps | 0.2982 | — | — |
| Parcels nonzero in both | 411 | — | — |
| Same sign among those parcels | 0.6131 | — | — |

Agreement supports a reversible state-associated spatial pattern in the source study.

Both contrasts use the same deep-anesthesia observations in the same 15 volunteers. Their agreement is not an independent replication.

[Luppi et al., primary paper and Figure 2, 4 and 5 source spreadsheets](https://doi.org/10.7554/eLife.88173). These are author-derived, group-level fMRI maps. The curated HCP workspace and clinical integrated-information contrasts are distinct measurements. Nodes and edges are dependent.

Run `python reproducibility/phase200_workspace_recovery.py /path/to/data`. [Calculation](../reproducibility/phase200_workspace_recovery.py) · [Full numerical result](../results/phase200_workspace_recovery.json)
