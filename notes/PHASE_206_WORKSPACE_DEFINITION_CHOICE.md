# Phase 206 — Does the choice of integration measure change the scientific answer?

Does the choice of integration measure change the scientific answer?

Compare corresponding signed, thresholded regional maps for the two published definitions. Negative values in the figure’s direction represent reduced integration in the impaired conditions.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Revised Phi negative regions | 12 | — | — |
| Original whole-minus-sum Phi negative regions | 0 | — | — |
| Revised Phi positive regions | 12 | — | — |
| Original whole-minus-sum Phi positive regions | 2 | — | — |

This isolates a major interpretation dependency: two plausible formulas do not recover identical decreases on the same underlying study.

The measures handle redundant information differently. Neither formula supplies an independent ground truth for subjective experience.

[Luppi et al., primary paper and Figure 2, 4 and 5 source spreadsheets](https://doi.org/10.7554/eLife.88173). These are author-derived, group-level fMRI maps. The curated HCP workspace and clinical integrated-information contrasts are distinct measurements. Nodes and edges are dependent.

Run `python reproducibility/phase206_workspace_definition_choice.py /path/to/data`. [Calculation](../reproducibility/phase206_workspace_definition_choice.py) · [Full numerical result](../results/phase206_workspace_definition_choice.json)
