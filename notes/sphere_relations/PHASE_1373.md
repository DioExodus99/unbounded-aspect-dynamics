# Phase 1373 · Word experiment 3, observer 2

Can one rigid motion estimated in experiment 2 describe this person's cue contrast in experiment 3? The two direct DNE readings are word identity and letter case. Each chart unit is one full probability unit.

| Cue | Word identity | Letter case | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 5.39% | 59.84% | (+0.0792, +0.8794, -0.4695) |
| Related clue | 27.77% | 59.14% | (+0.3892, +0.8290, -0.4016) |

The readings changed by **+22.38 and -0.70 percentage points**. Their spherical separation was 18.49°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 4.90° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 0.56° from the starting circle that preserves the second direct reading and 5.58° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted letter case | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 5.39% | 59.84% | 15.83 |
| Source target mean | 35.70% | 71.34% | 10.29 |
| Planar translation | 27.11% | 61.92% | 2.02 |
| Mean plus scaled baseline difference | 29.01% | 64.01% | 3.55 |
| Planar rigid motion | 28.27% | 60.98% | 1.35 |
| Spherical rigid rotation | 27.08% | 60.11% | 0.84 |

The spherical rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)
