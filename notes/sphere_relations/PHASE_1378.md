# Phase 1378 · Word experiment 3, observer 7

Can one rigid motion estimated in experiment 2 describe this person's cue contrast in experiment 3? The two direct DNE readings are word identity and letter case. Each chart unit is one full probability unit.

| Cue | Word identity | Letter case | Spherical coordinates (X, Y, Z) |
| --- | ---: | ---: | --- |
| Unrelated clue | 19.55% | 62.95% | (+0.2726, +0.8776, -0.3942) |
| Related clue | 36.70% | 68.30% | (+0.4584, +0.8531, -0.2491) |

The readings changed by **+17.15 and +5.35 percentage points**. Their spherical separation was 13.62°. A common rigid rotation also has to preserve the angles from this observer to every other observer. Those angles changed by 3.38° on average in absolute value. This second calculation uses the observed outcomes for description.

As an additional descriptive check, the endpoint lies 3.92° from the starting circle that preserves the second direct reading and 2.81° from the starting circle that preserves spherical Y. These circles usually differ. [Equation and control](PHASE_1452.md)

| Transferred rule | Predicted word identity | Predicted letter case | Two-reading error (pp RMSE) |
| --- | ---: | ---: | ---: |
| Unchanged readings | 19.55% | 62.95% | 12.70 |
| Source target mean | 35.70% | 71.34% | 2.26 |
| Planar translation | 41.27% | 65.03% | 3.97 |
| Mean plus scaled baseline difference | 40.04% | 66.43% | 2.70 |
| Planar rigid motion | 41.97% | 65.72% | 4.15 |
| Spherical rigid rotation | 42.14% | 64.52% | 4.68 |

The planar rigid model had the smaller error on this record. All model parameters came from the source experiment. The baseline pair comes from this observer. The comparison uses estimated rates in distinct conditions and cannot recover the trajectory of a single trial.

[Transfer results](../SPHERICAL_DNE_1354_1453.md) · [All predictions](../../results/sphere_relations/forecasts.tsv) · [Protocol](../../reproducibility/sphere_relations/PROTOCOL.md)
