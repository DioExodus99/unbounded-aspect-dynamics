# Phase 1361 · Word experiment 2, observer 8

Can one rigid motion estimated in experiment 3 describe this person's cue contrast in experiment 2? The two direct DNE readings are word identity and word position. Each chart unit is one full probability unit.

| Cue | Word identity | Word position | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 23.32% | 71.73% | (+0.2973, +0.9144, -0.2748) |
| Related clue | 31.00% | 71.83% | (+0.3845, +0.8912, -0.2407) |

The readings changed by **+7.67 and +0.11 percentage points**. Their spherical separation was 5.53°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 5.58° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 0.08° from the starting circle that preserves the second direct reading and 3.09° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted word position | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 23.32% | 71.73% | 5.42 |
| Source target mean | 45.13% | 67.86% | 10.38 |
| Planar translation | 42.17% | 71.90% | 7.90 |
| Mean plus scaled baseline difference | 43.19% | 70.50% | 8.68 |
| Planar rigid motion | 42.88% | 72.34% | 8.41 |
| Spherical rigid rotation | 42.27% | 72.17% | 7.98 |

The spherical rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)
