# Phase 1421 · Bar experiment 3, observer 1

Can one rigid motion estimated in experiment 2 describe this person's cue contrast in experiment 3? The two direct DNE readings are color target nearest and tilt target nearest. Each chart unit is one full probability unit.

| Cue | Color target nearest | Tilt target nearest | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Neutral cue | 77.08% | 65.62% | (+0.7614, +0.6482, +0.0123) |
| Switch cue | 87.50% | 59.38% | (+0.8262, +0.5606, +0.0558) |

The readings changed by **+10.42 and -6.25 percentage points**. Their spherical separation was 6.73°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 6.22° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 3.32° from the starting circle that preserves the second direct reading and 6.31° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted color target nearest | Predicted tilt target nearest | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 77.08% | 65.62% | 8.59 |
| Source target mean | 78.08% | 58.79% | 6.67 |
| Planar translation | 81.10% | 71.14% | 9.47 |
| Mean plus scaled baseline difference | 80.44% | 68.43% | 8.12 |
| Planar rigid motion | 81.19% | 71.12% | 9.43 |
| Spherical rigid rotation | 80.46% | 71.32% | 9.80 |

The planar rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)
