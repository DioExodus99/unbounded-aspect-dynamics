# Phase 1362 · Word experiment 2, observer 9

Can one rigid motion estimated in experiment 3 describe this person's cue contrast in experiment 2? The two direct DNE readings are word identity and word position. Each chart unit is one full probability unit.

| Cue | Word identity | Word position | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 8.74% | 66.84% | (+0.1202, +0.9191, -0.3752) |
| Related clue | 17.31% | 67.42% | (+0.2333, +0.9083, -0.3472) |

The readings changed by **+8.57 and +0.58 percentage points**. Their spherical separation was 6.70°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 7.73° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 0.45° from the starting circle that preserves the second direct reading and 1.52° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted word position | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 8.74% | 66.84% | 6.07 |
| Source target mean | 45.13% | 67.86% | 19.67 |
| Planar translation | 27.59% | 67.01% | 7.27 |
| Mean plus scaled baseline difference | 33.66% | 67.30% | 11.56 |
| Planar rigid motion | 27.69% | 69.94% | 7.55 |
| Spherical rigid rotation | 25.97% | 69.48% | 6.29 |

The spherical rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)
