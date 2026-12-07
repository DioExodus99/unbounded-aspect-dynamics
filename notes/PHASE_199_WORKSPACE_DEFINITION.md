# Phase 199 — Can the published cortical workspace be recovered from strength ranks?

Can the published cortical workspace be recovered from strength ranks?

Implement the published strength-rank rule on both full HCP matrices. Compare the first 400 cortical rows with nonzero entries in the released cortical role map.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Cortical parcels in released role map | 400 | — | — |
| Nonzero author-labeled cortical parcels | 196 | — | — |
| Positive strength-rank difference, cortical rows | 196 | — | — |
| Agreement fraction | 1 | — | — |
| Jaccard of workspace membership | 1 | — | — |

This checks a reproducible meaning for a proposed distributed core. The published map values themselves carry role scores, so only membership is compared.

A rank-defined workspace is relative to a reference brain and parcel atlas. Near-boundary differences can occur under alternative handling of ranks or zero map entries.

[Luppi et al., primary paper and Figure 2, 4 and 5 source spreadsheets](https://doi.org/10.7554/eLife.88173). These are author-derived, group-level fMRI maps. The curated HCP workspace and clinical integrated-information contrasts are distinct measurements. Nodes and edges are dependent.

Run `python reproducibility/phase199_workspace_definition.py /path/to/data`. [Calculation](../reproducibility/phase199_workspace_definition.py) · [Full numerical result](../results/phase199_workspace_definition.json)
