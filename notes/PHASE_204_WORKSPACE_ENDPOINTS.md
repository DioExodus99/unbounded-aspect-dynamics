# Phase 204 — Do the shared decreases concentrate in the independently mapped cortical workspace?

Do the shared decreases concentrate in the independently mapped cortical workspace?

Cross-reference unique cortical endpoints of the clinical result with the separately derived HCP workspace. Count each endpoint once and report the background fraction.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Fraction of all cortical parcels in workspace | 0.49 | — | — |
| decrease unique endpoints | 12 | — | — |
| decrease cortical endpoints in workspace | 11 | — | — |
| decrease cortical endpoints examined | 12 | — | — |
| increase unique endpoints | 12 | — | — |
| increase cortical endpoints in workspace | 10 | — | — |
| increase cortical endpoints examined | 12 | — | — |

This is closer to the proposed synergy hypothesis than a uniform average change. It tests whether location matters.

The released mask is group-level. Spatial autocorrelation and endpoint selection preclude an ordinary independent-node significance test.

[Luppi et al., primary paper and Figure 2, 4 and 5 source spreadsheets](https://doi.org/10.7554/eLife.88173). These are author-derived, group-level fMRI maps. The curated HCP workspace and clinical integrated-information contrasts are distinct measurements. Nodes and edges are dependent.

Run `python reproducibility/phase204_workspace_endpoints.py /path/to/data`. [Calculation](../reproducibility/phase204_workspace_endpoints.py) · [Full numerical result](../results/phase204_workspace_endpoints.json)
