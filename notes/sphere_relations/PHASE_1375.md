# Phase 1375 · Word experiment 3, observer 4

Can one rigid motion estimated in experiment 2 describe this person's cue contrast in experiment 3? The two direct DNE readings are word identity and letter case. Each chart unit is one full probability unit.

| Cue | Word identity | Letter case | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 20.38% | 69.36% | (+0.2677, +0.9111, -0.3135) |
| Related clue | 46.32% | 68.43% | (+0.5505, +0.8133, -0.1885) |

The readings changed by **+25.94 and -0.94 percentage points**. Their spherical separation was 18.66°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 3.91° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 0.63° from the starting circle that preserves the second direct reading and 11.24° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted letter case | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 20.38% | 69.36% | 18.35 |
| Source target mean | 35.70% | 71.34% | 7.78 |
| Planar translation | 42.10% | 71.44% | 3.67 |
| Mean plus scaled baseline difference | 40.68% | 71.42% | 4.51 |
| Planar rigid motion | 42.04% | 72.19% | 4.03 |
| Spherical rigid rotation | 42.42% | 71.70% | 3.60 |

The spherical rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)
