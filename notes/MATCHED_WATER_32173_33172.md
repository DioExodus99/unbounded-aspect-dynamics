# When a water molecule comes back to sodium

**Phases 32173–33172** · 1,000 registered questions · 4,000 held-out checks · 8,000 perspective questions and answers

A water molecule seen near a sodium ion in two snapshots can have left and returned in between. In four new salt-water simulations, recording positions more frequently exposed 451 additional departures and returns among 945 observations that looked continuously occupied from their endpoints. The proposed starting-snapshot clue for identifying which water would leave gave an inconsistent forecast.

## Same trajectory, different recording speed

At each eligible start, we recorded the identities of waters within 0.32 nm of sodium. After 50 picoseconds (ps), 945 of 5,206 original water observations were back inside or had remained there. We looked between those endpoints at two recording intervals on exactly the same paths. A return needed at least one sampled position outside the boundary followed by presence at the endpoint.

| Simulation seed | Present at both ends | Return seen every 0.25 ps | Return seen every 10 ps |
|---|---:|---:|---:|
| 32173 | 317 | 251 (79.2%) | 84 (26.5%) |
| 32373 | 253 | 140 (55.3%) | 45 (17.8%) |
| 32573 | 162 | 80 (49.4%) | 24 (14.8%) |
| 32773 | 213 | 196 (92.0%) | 63 (29.6%) |
| **Pooled** | **945** | **667 (70.6%)** | **216 (22.9%)** |

The finer grid includes every coarse snapshot, so its count can only increase. The measured result is the size of that increase, 47.7 percentage points pooled and 34.6–62.4 points across the runs. A crossing can be a brief motion across a geometric boundary. The definition does not require a broken chemical bond or a minimum time outside the shell. Even a quarter-picosecond grid can miss faster crossings.

## Can a single snapshot identify which water will leave?

Before scoring these runs we froze the earlier NavMs model and its reference forecast. The model adds one yes/no clue to the starting water count: whether another water oxygen is within 0.285 nm of the tagged water. Its target is the original water being absent at 50 ps with a new water present. It met both criteria in **two of four runs**. Lower Brier error and ranking above 50% in every supported run and pooled were required for replication.

| Seed | Gain over water count, ordinary model | Within-ion ranking |
|---|---:|---:|
| 32173 | +0.000328 | 50.9% |
| 32373 | −0.000081 | 49.5% |
| 32573 | −0.000142 | 46.4% |
| 32773 | +0.000026 | 50.7% |
| **Pooled** | **+0.000038** | **49.7%** |

On the same 5,206 observations, water count alone had Brier error 0.151520, ordinary pooling 0.151482, and sphere pooling 0.151469. The sphere represents a probability as the coordinates (√p, √(1−p)) and takes a normalized midpoint. Both methods used the same inputs. The small pooled sphere advantage did not make the clue a reliable way to select the departing water. The earlier independent Toyota trajectory also challenged this forecast. The secondary NavMs outer-distance cone forecast had too few mixed-outcome ion-origins for a supported ranking decision in any individual run.

## What all 1,000 questions said

Each row below represents 200 questions crossing the region, prediction horizon, event and starting clue. We fit each forecast on three simulations and tested on the fourth, repeating for every held-out run. The two frozen NavMs comparisons above sit outside this fitting procedure.

| Question tested | Passed all four | Mixed | Failed all four | Insufficient in at least one |
|---|---:|---:|---:|---:|
| Does the clue beat starting water count? | 36 | 119 | 25 | 20 |
| Can it rank waters around the same starting ion? | 44 | 117 | 9 | 30 |
| Does sphere pooling beat ordinary pooling? | 10 | 160 | 10 | 20 |
| Does the clue help after adjusting for nearby chloride? | 39 | 112 | 29 | 20 |
| Does the clue help with nonoverlapping scoring horizons? | 43 | 105 | 7 | 45 |
| **Total** | **172** | **613** | **80** | **135** |

A pass means the observed difference favored the registered direction by more than numerical tolerance and met minimum case counts. The questions share data, and closely spaced origins reuse the same ions and waters. These counts describe repeatability across four starts. They do not furnish 1,000 independent experiments or a significance test. The runs share a water template and force field, have five ion pairs each, a short warm-up, fixed volume and only 100 ps of production each. The project’s consciousness hypothesis has no measured outcome in this study.

## What would move the result forward?

Distinguish a momentary radius crossing from sustained exchange by specifying a second distance or a minimum time outside before scoring new data. A longer trajectory with another water and ion model would test whether the size of the recording-interval effect transfers. An independent analysis using uncertainty across simulation starts would help judge how much precision these short runs support.

[Browse the 1,000 phases](../results/matched_water/README.md) · [Registered protocol](../reproducibility/matched_water/PROTOCOL.md) · [Code and replay instructions](../reproducibility/matched_water/README.md) · [Contribute a check or citation](https://github.com/DioExodus99/unbounded-aspect-dynamics/issues/7)

[Follow-up sensitivity analysis and proposed sodium hydration experiment](SODIUM_HYDRATION_MEASUREMENT_DESIGN.md)
