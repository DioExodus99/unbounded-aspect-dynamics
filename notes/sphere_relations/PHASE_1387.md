# Phase 1387 · Word experiment 3, observer 16

Can one rigid motion estimated in experiment 2 describe this person's cue contrast in experiment 3? The two direct DNE readings are word identity and letter case. Each chart unit is one full probability unit.

| Cue | Word identity | Letter case | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 22.92% | 63.02% | (+0.3162, +0.8694, -0.3796) |
| Related clue | 29.88% | 63.14% | (+0.4016, +0.8487, -0.3441) |

The readings changed by **+6.96 and +0.12 percentage points**. Their spherical separation was 5.43°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 6.47° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 0.09° from the starting circle that preserves the second direct reading and 2.32° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted letter case | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 22.92% | 63.02% | 4.92 |
| Source target mean | 35.70% | 71.34% | 7.11 |
| Planar translation | 44.63% | 65.10% | 10.53 |
| Mean plus scaled baseline difference | 42.65% | 66.48% | 9.34 |
| Planar rigid motion | 45.30% | 66.19% | 11.12 |
| Spherical rigid rotation | 45.88% | 64.89% | 11.39 |

The planar rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)
