# Phase 1380 · Word experiment 3, observer 9

Can one rigid motion estimated in experiment 2 describe this person's cue contrast in experiment 3? The two direct DNE readings are word identity and letter case. Each chart unit is one full probability unit.

| Cue | Word identity | Letter case | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 27.60% | 62.50% | (+0.3764, +0.8522, -0.3635) |
| Related clue | 54.45% | 59.73% | (+0.6587, +0.7226, -0.2097) |

The readings changed by **+26.85 and -2.77 percentage points**. Their spherical separation was 19.96°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 3.70° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 1.90° from the starting circle that preserves the second direct reading and 12.18° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted letter case | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 27.60% | 62.50% | 19.09 |
| Source target mean | 35.70% | 71.34% | 15.60 |
| Planar translation | 49.32% | 64.58% | 4.99 |
| Mean plus scaled baseline difference | 46.30% | 66.08% | 7.31 |
| Planar rigid motion | 50.02% | 66.22% | 5.56 |
| Spherical rigid rotation | 51.24% | 64.70% | 4.19 |

The spherical rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)
