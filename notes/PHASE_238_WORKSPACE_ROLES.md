# Phase 238 — Are the affected links confined to one functional role in the proposed workspace?

Are the affected links confined to one functional role in the proposed workspace?

Count each affected cortical endpoint once per direction. Within the independent healthy reference map, positive participation-rank differences identify gateways, negative ones broadcasters and zero denotes an unassigned parcel.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Gateway parcels in the full cortical role map | 94 | — | — |
| Broadcaster parcels in the full cortical role map | 102 | — | — |
| decreasing unique cortical endpoints, gateway | 11 | — | — |
| decreasing unique cortical endpoints, broadcaster | 0 | — | — |
| decreasing unique cortical endpoints, outside | 1 | — | — |
| increasing unique cortical endpoints, gateway | 5 | — | — |
| increasing unique cortical endpoints, broadcaster | 5 | — | — |
| increasing unique cortical endpoints, outside | 2 | — | — |

This tests an anatomically narrower claim about where the shared changes concentrate. A role can be represented in both directions.

Group labels describe relative participation ranks. The endpoint counts are spatially dependent and do not measure causal communication.

[Luppi et al., methods and source spreadsheets for figures 2 and 5](https://doi.org/10.7554/eLife.88173). These are group-level maps with selected connections.

Run `python reproducibility/phase238_workspace_roles.py /path/to/data`. [Calculation](../reproducibility/phase238_workspace_roles.py) · [Full numerical result](../results/phase238_workspace_roles.json)
