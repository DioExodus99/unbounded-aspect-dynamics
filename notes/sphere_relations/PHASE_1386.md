# Phase 1386 · Word experiment 3, observer 15

Can one rigid motion estimated in experiment 2 describe this person's cue contrast in experiment 3? The two direct DNE readings are word identity and letter case. Each chart unit is one full probability unit.

| Cue | Word identity | Letter case | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 22.12% | 72.48% | (+0.2811, +0.9208, -0.2704) |
| Related clue | 47.33% | 67.93% | (+0.5616, +0.8061, -0.1866) |

The readings changed by **+25.20 and -4.54 percentage points**. Their spherical separation was 18.09°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 3.10° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 3.03° from the starting circle that preserves the second direct reading and 13.33° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted letter case | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 22.12% | 72.48% | 18.11 |
| Source target mean | 35.70% | 71.34% | 8.57 |
| Planar translation | 43.84% | 74.56% | 5.29 |
| Mean plus scaled baseline difference | 42.04% | 73.85% | 5.61 |
| Planar rigid motion | 43.41% | 75.49% | 6.02 |
| Spherical rigid rotation | 43.99% | 75.37% | 5.76 |

The spherical rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)
