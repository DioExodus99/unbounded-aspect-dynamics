# Phase 1383 · Word experiment 3, observer 12

Can one rigid motion estimated in experiment 2 describe this person's cue contrast in experiment 3? The two direct DNE readings are word identity and letter case. Each chart unit is one full probability unit.

| Cue | Word identity | Letter case | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 36.96% | 60.75% | (+0.4909, +0.8070, -0.3283) |
| Related clue | 50.52% | 55.73% | (+0.6453, +0.7118, -0.2773) |

The readings changed by **+13.56 and -5.02 percentage points**. Their spherical separation was 10.81°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 3.66° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 3.61° from the starting circle that preserves the second direct reading and 8.42° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted letter case | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 36.96% | 60.75% | 10.23 |
| Source target mean | 35.70% | 71.34% | 15.22 |
| Planar translation | 58.67% | 62.83% | 7.65 |
| Mean plus scaled baseline difference | 53.58% | 64.72% | 6.71 |
| Planar rigid motion | 59.51% | 65.58% | 9.43 |
| Spherical rigid rotation | 62.28% | 63.48% | 9.96 |

The planar rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)
