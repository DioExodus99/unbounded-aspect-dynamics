# Phase 239 — How much does the net integration score depend on one connection?

How much does the net integration score depend on one connection?

Delete one selected connection at a time, preserving all other source scores. Recompute the signed balance of decreases and increases.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Original selected-edge score sum | -25.37 | — | — |
| Minimum sum after deleting one edge | -48.34 | — | — |
| Maximum sum after deleting one edge | 4.86 | — | — |
| Deletions reversing the original sign | 2 | — | — |
| Distinct deletions | 20 | — | — |

The influence range tells us whether the overall sign depends on a single influential edge in the released table.

Deleting edges is a sensitivity analysis on selected statistics. It cannot substitute for repeating the study on new people.

[Luppi et al., methods and source spreadsheets for figures 2 and 5](https://doi.org/10.7554/eLife.88173). These are group-level maps with selected connections.

Run `python reproducibility/phase239_edge_influence.py /path/to/data`. [Calculation](../reproducibility/phase239_edge_influence.py) · [Full numerical result](../results/phase239_edge_influence.json)
