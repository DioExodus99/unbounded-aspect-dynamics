# Phase 1372 · Word experiment 3, observer 1

Can one rigid motion estimated in experiment 2 describe this person's cue contrast in experiment 3? The two direct DNE readings are word identity and letter case. Each chart unit is one full probability unit.

| Cue | Word identity | Letter case | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 36.89% | 80.73% | (+0.4127, +0.9031, -0.1187) |
| Related clue | 56.71% | 76.34% | (+0.5956, +0.8017, -0.0502) |

The readings changed by **+19.83 and -4.39 percentage points**. Their spherical separation was 12.64°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 3.72° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 2.59° from the starting circle that preserves the second direct reading and 11.28° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted letter case | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 36.89% | 80.73% | 14.36 |
| Source target mean | 35.70% | 71.34% | 15.27 |
| Planar translation | 58.61% | 82.81% | 4.77 |
| Mean plus scaled baseline difference | 53.53% | 80.27% | 3.57 |
| Planar rigid motion | 57.11% | 85.41% | 6.42 |
| Spherical rigid rotation | 59.56% | 87.00% | 7.80 |

The planar rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)
