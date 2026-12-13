# Can finer time steps rescue a difficult comparison?

**A longer presentation helped in this model. Packing more steps into the same time did not get a single matched pair across the full threshold.** The two changes are different. This follow-up used the same two answer rules as the [opening versus finish comparison](../recovery/README.md). The 633,101,285 designs extend that study. Each starts at the middle level, has a flat final third, and holds both the number and total size of changes equal between samples.

[Local advance plan](../../reproducibility/duration/PLAN.md) · [Ordered results](../../phases/duration/README.md) · [Replay](../../reproducibility/duration/README.md) · [Summary](summary.json) · [Means](means.csv) · [Audit](verification.json)

## Fixed and extended duration

Use 15, 18 or 21 slots. One original unit equals one step of the earlier 12-slot presentation. In a fixed window, subdividing it makes each step shorter and the same lag occupies more steps. In the extended version each step again gets a full original unit. Keep nominal total volume and level histogram matched within the pair. A future bench experiment must log actual volume, flow and signal at the outlet and intended contact point. Longer delivery can change other physical variables as well. The simulator contains no physiology.

| Screen | Exact passes |
|---|---:|
| Strong mixing and delay at fixed duration, environment 4 | 0 |
| Strong mixing and delay at extended duration, environment 5 | 122,129 |
| All four fixed-duration environments and at least chance in 5 | 0 |
| Sampled full passes, all of which fail the exact screen | 0 |

Thresholds were 55% joint balanced accuracy, with half credit for abstention, and 50% coverage. Environment 5 alone is only one test. The probability model for the short answer once again made no difference to the optimal two-answer decision relative to the long answer. A perfect copy of a response law remains indistinguishable in all tests of those observations.

## Independent mathematical check

After seeing early results we derived a bound. The difference between the unrounded opening and weak-finish evidence is 24 times the dot product of a filter vector c with the A minus B level differences, divided by third length m. The vector c contains the sum of the opening and ending impulse weights in open slots. A constant can be subtracted from every c because the level differences sum to zero. Their absolute values are at most two. Subtracting the median gives the upper bound

$$
|b_E-b_W| \;\le\; (48/m)\sum_i |c_i-\operatorname{median}(c)|.
$$

Here the two b values are before response rounding. The fixed-duration slow filter gives bounds of 10.3123, 10.6025 and 10.9446 rounded upward for 15, 18 and 21 slots. Rounding the two responses can add at most one. A rounded gap of at least 13 is needed for 55% because the exact score for unequal opening evidence is 1/2 plus the directed integer difference divided by 256. With equal evidence the frozen rule abstains. Thus the slow setting rules out a primary pass before any generated trials are used. The [integer record](time_bound.csv) uses the quantized 2⁻²⁴ filter weights specified in the plan. The bound applies only to this measurement model.

## Exploratory sensitivity to time and rounding

[Search results](time_extension.json) · [Every one-percentage-point step](sensitivity.csv) · [Direct convolution checks](sensitivity.json)

Stretch each profile from its original total duration in one-percentage-point increments to one original unit per step. Recalculate all four delivery checks at each duration and require at least chance in the fully stretched slow control. We screen out pairs whose maximum possible unrounded gap cannot reach 12. Rounding can add at most one. The remaining pairs are enumerated directly. Unrounded sensitivity uses the same quantized impulse weights but removes the rounding of response strengths. With noninteger strengths the same long-answer threshold rule is retained.

| Slots | First rounded pass | First unrounded pass | Unrounded passes at longest time |
|---|---:|---:|---:|
| 15 | None through 125% | None through 125% | 0 |
| 18 | 129% | 133% | 49 |
| 21 | 123% | 129% | 16,601 |

Time is reported as a percentage of the 12-step window. The first rounded 21-slot success scored only 54.73% without rounding. At 129%, the same pair reached 55.05% unrounded. These are first points on a discrete grid. They do not identify an optimum for humans.

## What survives miscalibration?

At the longest time tested, take all pairs passing without response rounding. The [additional challenge](calibration.csv) independently varies the mixing time constant, lag and response gain by the stated percentage. Check each low, nominal and high combination across four delivery models. No actual calibration data determine these perturbations. Here the continuous convolution also omits 2⁻²⁴ coefficient rounding. A unique trace means the entire sequence of level differences, oriented to give positive opening evidence.

| Variation in three parameters | 18-slot pairs | 21-slot pairs | Distinct 21-slot difference traces |
|---:|---:|---:|---:|
| 0% | 49 | 16,601 | 5,411 |
| ±5% | 3 | 2,772 | 1,024 |
| ±10% | 0 | 45 | 22 |
| ±15% | 0 | 2 | 1 |
| ±20% | 0 | 0 | 0 |

The [two survivors](survivors.json) use program pairs 1,775,774,636 and 1,775,774,666 at extended duration. They reduce to the same directed difference. Their minimum score at ±15% is 55.0485%, barely over the screen. Both fail the original fixed-duration primary endpoint. They provide one pattern for an equipment test. No salt dose, safe exposure, delivery speed or expected human effect follows. If measured traces cannot preserve the intended start and ending or these limits look implausible, stop and use a simpler fixed-reference pilot. The more extensive scans did not receive additional phase numbers.
