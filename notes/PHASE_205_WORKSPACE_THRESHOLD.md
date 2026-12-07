# Phase 205 — Does choosing a stricter threshold preserve the same regional result?

Does choosing a stricter threshold preserve the same regional result?

Use the authors’ base combined, F>12 intensity and extent-criterion maps at 454 regions. Compare their nonzero support.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Original nonzero regions | 24 | — | — |
| Stricter intensity criterion | 13 | — | — |
| Extent criterion | 18 | — | — |
| Original vs stricter support Jaccard | 0.5417 | — | — |
| Original vs extent support Jaccard | 0.75 | — | — |

Partial overlap distinguishes robustness of a broad pattern from stability of each proposed core member.

Thresholding changes sensitivity and the null being tested. These alternatives reuse the same subjects.

[Luppi et al., primary paper and Figure 2, 4 and 5 source spreadsheets](https://doi.org/10.7554/eLife.88173). These are author-derived, group-level fMRI maps. The curated HCP workspace and clinical integrated-information contrasts are distinct measurements. Nodes and edges are dependent.

Run `python reproducibility/phase205_workspace_threshold.py /path/to/data`. [Calculation](../reproducibility/phase205_workspace_threshold.py) · [Full numerical result](../results/phase205_workspace_threshold.json)
