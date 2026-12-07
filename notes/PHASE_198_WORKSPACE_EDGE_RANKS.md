# Phase 198 — Do synergistic and redundant interactions rank the same brain connections highly?

Do synergistic and redundant interactions rank the same brain connections highly?

Use the published 454-region group-average matrices from 100 Human Connectome Project participants. Drop self-connections and use one triangle only.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Undirected off-diagonal region pairs | 1.028e+05 | — | — |
| Spearman correlation, synergy vs redundancy across edges | 0.4564 | — | — |
| Overlap of top deciles (Jaccard) | 0.1054 | — | — |

Rank correlation and overlap test whether the two information quantities select the same network. Neither requires that their numerical scales be commensurate.

These are relationships among group-average spatial measurements. The correlations have no independent-observer standard error here.

[Luppi et al., primary paper and Figure 2, 4 and 5 source spreadsheets](https://doi.org/10.7554/eLife.88173). These are author-derived, group-level fMRI maps. The curated HCP workspace and clinical integrated-information contrasts are distinct measurements. Nodes and edges are dependent.

Run `python reproducibility/phase198_workspace_edge_ranks.py /path/to/data`. [Calculation](../reproducibility/phase198_workspace_edge_ranks.py) · [Full numerical result](../results/phase198_workspace_edge_ranks.json)
