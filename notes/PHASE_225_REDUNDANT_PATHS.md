# Phase 225 — Can a distributed process survive loss of either component?

Can a distributed process survive loss of either component?

Compare two logical systems under selective and joint disabling. Both function with both inputs present.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| backup (OR) output with one intact path | 1 | — | — |
| backup (OR) output with neither path | 0 | — | — |
| backup (OR) two-input intervention contrast | -1 | — | — |
| joint requirement (AND) output with one intact path | 0 | — | — |
| joint requirement (AND) output with neither path | 0 | — | — |
| joint requirement (AND) two-input intervention contrast | 1 | — | — |

A failed single-site necessity test is compatible with redundant pathways. The two-factor intervention distinguishes this from requiring both components.

This is a model of availability. Redundant possibilities cannot be used to immunize a theory from all perturbation tests.

[Williams and Beer, partial information decomposition](https://arxiv.org/abs/1004.2515) · [Luppi et al., definitions and limitations of measures of integration](https://doi.org/10.7554/eLife.88173). These are exact finite examples or explicitly specified thought experiments. They do not contain a label for private experience.

Run `python reproducibility/phase225_redundant_paths.py /path/to/data`. [Calculation](../reproducibility/phase225_redundant_paths.py) · [Full numerical result](../results/phase225_redundant_paths.json)
