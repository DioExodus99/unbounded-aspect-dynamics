# Phase 203 — Is the net direction explained by connection count or by the weights?

Is the net direction explained by connection count or by the weights?

Sum each retained, signed statistical edge score exactly once. Compare the result to the published rounded net balance.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Sum of signed decrease scores | -184.8 | — | — |
| Sum of signed increase scores | 159.5 | — | — |
| Difference after combining signed scores | -25.37 | — | — |
| Published rounded net | -25.37 | — | — |

Equal numbers of changing edges can still have a net directional balance because their weights differ.

These are signed statistical scores subject to selection, not quantities of energy or bits gained by a person.

[Luppi et al., primary paper and Figure 2, 4 and 5 source spreadsheets](https://doi.org/10.7554/eLife.88173). These are author-derived, group-level fMRI maps. The curated HCP workspace and clinical integrated-information contrasts are distinct measurements. Nodes and edges are dependent.

Run `python reproducibility/phase203_workspace_weight.py /path/to/data`. [Calculation](../reproducibility/phase203_workspace_weight.py) · [Full numerical result](../results/phase203_workspace_weight.json)
