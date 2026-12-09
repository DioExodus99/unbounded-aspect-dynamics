# Identification of ion-pair lifetimes · Spherical versus ordinary pooling

Every heading opens one four-test series. Score means ordinary loss minus spherical loss.

## Phase 21675

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000217603660125798 | 50 | Ordinary 0.2321611177, sphere 0.2319435141. Source rule groups 283/450, 14/50. Destination 280/450, 5/50. |
| Forward log loss | pass | 0.000442226479107521 | 50 | Ordinary 0.657164062, sphere 0.6567218355. Source rule groups 283/450, 14/50. Destination 280/450, 5/50. |
| Reverse Brier loss | pass | 0.000237324511506348 | 50 | Ordinary 0.23153434, sphere 0.2312970155. Source rule groups 280/450, 5/50. Destination 283/450, 14/50. |
| Reverse log loss | pass | 0.000537306351656053 | 50 | Ordinary 0.6557359152, sphere 0.6551986089. Source rule groups 280/450, 5/50. Destination 283/450, 14/50. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21680

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: both [concentration span reaching at least 0.5 M] and [strong spectral masking]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000157369666095503 | 50 | Ordinary 0.1827917563, sphere 0.1829491259. Source rule groups 95/450, 20/50. Destination 97/450, 28/50. |
| Forward log loss | fail | -0.000364474419591754 | 50 | Ordinary 0.5503802088, sphere 0.5507446832. Source rule groups 95/450, 20/50. Destination 97/450, 28/50. |
| Reverse Brier loss | pass | 1.09047250151928e-05 | 50 | Ordinary 0.1743358779, sphere 0.1743249732. Source rule groups 97/450, 28/50. Destination 95/450, 20/50. |
| Reverse log loss | pass | 2.89425438249058e-05 | 50 | Ordinary 0.5324605429, sphere 0.5324316004. Source rule groups 97/450, 28/50. Destination 95/450, 20/50. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21685

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.18823346230168e-05 | 120 | Ordinary 0.2438019364, sphere 0.2438438187. Source rule groups 207/380, 90/120. Destination 195/360, 90/140. |
| Forward log loss | fail | -9.42372977794648e-05 | 120 | Ordinary 0.6806548972, sphere 0.6807491345. Source rule groups 207/380, 90/120. Destination 195/360, 90/140. |
| Reverse Brier loss | pass | 1.95544972490247e-05 | 120 | Ordinary 0.2385572548, sphere 0.2385377003. Source rule groups 195/360, 90/140. Destination 207/380, 90/120. |
| Reverse log loss | pass | 4.09753217206488e-05 | 120 | Ordinary 0.6699937995, sphere 0.6699528242. Source rule groups 195/360, 90/140. Destination 207/380, 90/120. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21690

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: both [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.65379482653028e-06 | 120 | Ordinary 0.1869060282, sphere 0.1869023744. Source rule groups 94/380, 21/120. Destination 99/360, 26/140. |
| Forward log loss | pass | 1.22021956663332e-05 | 120 | Ordinary 0.5606091159, sphere 0.5605969137. Source rule groups 94/380, 21/120. Destination 99/360, 26/140. |
| Reverse Brier loss | pass | 1.92897209604914e-05 | 120 | Ordinary 0.1768012175, sphere 0.1767819277. Source rule groups 99/360, 26/140. Destination 94/380, 21/120. |
| Reverse log loss | pass | 5.56304154233356e-05 | 120 | Ordinary 0.5383925904, sphere 0.53833696. Source rule groups 99/360, 26/140. Destination 94/380, 21/120. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21695

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000306512712965529 | 120 | Ordinary 0.2314628373, sphere 0.2311563245. Source rule groups 195/380, 102/120. Destination 175/360, 110/140. |
| Forward log loss | pass | 0.000777282697546733 | 120 | Ordinary 0.6539602881, sphere 0.6531830054. Source rule groups 195/380, 102/120. Destination 175/360, 110/140. |
| Reverse Brier loss | pass | 0.000395215231390411 | 120 | Ordinary 0.2278376813, sphere 0.2274424661. Source rule groups 175/360, 110/140. Destination 195/380, 102/120. |
| Reverse log loss | pass | 0.000907564786549964 | 120 | Ordinary 0.6471682142, sphere 0.6462606494. Source rule groups 175/360, 110/140. Destination 195/380, 102/120. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21700

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: both [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000198615651179651 | 120 | Ordinary 0.1817473112, sphere 0.1815486955. Source rule groups 104/380, 11/120. Destination 112/360, 13/140. |
| Forward log loss | pass | 0.000768223141512814 | 120 | Ordinary 0.5449964022, sphere 0.544228179. Source rule groups 104/380, 11/120. Destination 112/360, 13/140. |
| Reverse Brier loss | pass | 0.000278601433441855 | 120 | Ordinary 0.1726908251, sphere 0.1724122236. Source rule groups 112/360, 13/140. Destination 104/380, 11/120. |
| Reverse log loss | pass | 0.000983658061967541 | 120 | Ordinary 0.5261626742, sphere 0.5251790161. Source rule groups 112/360, 13/140. Destination 104/380, 11/120. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21705

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 9.16158398340805e-05 | 50 | Ordinary 0.2411563829, sphere 0.2410647671. Source rule groups 252/450, 45/50. Destination 246/450, 39/50. |
| Forward log loss | pass | 0.000246146926524027 | 50 | Ordinary 0.6746374824, sphere 0.6743913354. Source rule groups 252/450, 45/50. Destination 246/450, 39/50. |
| Reverse Brier loss | pass | 0.00019289729359015 | 50 | Ordinary 0.2359528436, sphere 0.2357599463. Source rule groups 246/450, 39/50. Destination 252/450, 45/50. |
| Reverse log loss | pass | 0.000439164571917061 | 50 | Ordinary 0.6642456625, sphere 0.6638064979. Source rule groups 246/450, 39/50. Destination 252/450, 45/50. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21710

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: both [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000410259432223142 | 50 | Ordinary 0.1838324377, sphere 0.1834221782. Source rule groups 114/450, 1/50. Destination 124/450, 1/50. |
| Forward log loss | pass | 0.00196005350605544 | 50 | Ordinary 0.5502089652, sphere 0.5482489117. Source rule groups 114/450, 1/50. Destination 124/450, 1/50. |
| Reverse Brier loss | pass | 0.00051021305850138 | 50 | Ordinary 0.1737279023, sphere 0.1732176892. Source rule groups 124/450, 1/50. Destination 114/450, 1/50. |
| Reverse log loss | pass | 0.00227816289218197 | 50 | Ordinary 0.5283105562, sphere 0.5260323933. Source rule groups 124/450, 1/50. Destination 114/450, 1/50. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21715

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: both [strong spectral masking] and [true rotation time above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000819104658109165 | 48 | Ordinary 0.223892421, sphere 0.2230733163. Source rule groups 288/452, 9/48. Destination 283/444, 2/56. |
| Forward log loss | pass | 0.00172370022145651 | 48 | Ordinary 0.6402699867, sphere 0.6385462865. Source rule groups 288/452, 9/48. Destination 283/444, 2/56. |
| Reverse Brier loss | pass | 0.000900081226920285 | 48 | Ordinary 0.2260104264, sphere 0.2251103452. Source rule groups 283/444, 2/56. Destination 288/452, 9/48. |
| Reverse log loss | pass | 0.00220850051195576 | 48 | Ordinary 0.6441685567, sphere 0.6419600562. Source rule groups 283/444, 2/56. Destination 288/452, 9/48. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21720

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: both [strong spectral masking] and [true rotation time above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000108652166080359 | 48 | Ordinary 0.1626916889, sphere 0.1625830367. Source rule groups 77/452, 38/48. Destination 83/444, 42/56. |
| Forward log loss | pass | 0.000239582532928884 | 48 | Ordinary 0.5050738333, sphere 0.5048342508. Source rule groups 77/452, 38/48. Destination 83/444, 42/56. |
| Reverse Brier loss | pass | 5.4787074748347e-05 | 48 | Ordinary 0.1540200785, sphere 0.1539652914. Source rule groups 83/444, 42/56. Destination 77/452, 38/48. |
| Reverse log loss | pass | 0.000175671370376274 | 48 | Ordinary 0.486040827, sphere 0.4858651557. Source rule groups 83/444, 42/56. Destination 77/452, 38/48. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21725

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: both [strong spectral masking] and [true association rate above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000410155277912216 | 48 | Ordinary 0.2296445708, sphere 0.2292344155. Source rule groups 286/452, 11/48. Destination 278/444, 7/56. |
| Forward log loss | pass | 0.000847202343272957 | 48 | Ordinary 0.6520272752, sphere 0.6511800729. Source rule groups 286/452, 11/48. Destination 278/444, 7/56. |
| Reverse Brier loss | pass | 0.000426618996085149 | 48 | Ordinary 0.2295481096, sphere 0.2291214906. Source rule groups 278/444, 7/56. Destination 286/452, 11/48. |
| Reverse log loss | pass | 0.000947558304614016 | 48 | Ordinary 0.6516850178, sphere 0.6507374595. Source rule groups 278/444, 7/56. Destination 286/452, 11/48. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21730

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: both [strong spectral masking] and [true association rate above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000144194456115049 | 48 | Ordinary 0.1794240615, sphere 0.179568256. Source rule groups 85/452, 30/48. Destination 96/444, 29/56. |
| Forward log loss | fail | -0.000299851397319251 | 48 | Ordinary 0.5431678319, sphere 0.5434676833. Source rule groups 85/452, 30/48. Destination 96/444, 29/56. |
| Reverse Brier loss | fail | -0.000200211606173645 | 48 | Ordinary 0.1679874265, sphere 0.1681876381. Source rule groups 96/444, 29/56. Destination 85/452, 30/48. |
| Reverse log loss | fail | -0.00041247715960635 | 48 | Ordinary 0.5173706932, sphere 0.5177831703. Source rule groups 96/444, 29/56. Destination 85/452, 30/48. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21735

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: both [true rotation time above the calibration median] and [true association rate above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.69299613339557e-06 | 140 | Ordinary 0.2443163682, sphere 0.2443146752. Source rule groups 208/360, 89/140. Destination 168/320, 117/180. |
| Forward log loss | pass | 3.61792937575434e-06 | 140 | Ordinary 0.6816767085, sphere 0.6816730906. Source rule groups 208/360, 89/140. Destination 168/320, 117/180. |
| Reverse Brier loss | pass | 7.41359548109277e-06 | 140 | Ordinary 0.2413442907, sphere 0.2413368771. Source rule groups 168/320, 117/180. Destination 208/360, 89/140. |
| Reverse log loss | pass | 1.54015040657596e-05 | 140 | Ordinary 0.6757107337, sphere 0.6756953322. Source rule groups 168/320, 117/180. Destination 208/360, 89/140. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21740

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: both [true rotation time above the calibration median] and [true association rate above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.69761382676315e-09 | 140 | Ordinary 0.187869621, sphere 0.1878696236. Source rule groups 83/360, 32/140. Destination 80/320, 45/180. |
| Forward log loss | fail | -7.59481455503419e-09 | 140 | Ordinary 0.5633569041, sphere 0.5633569117. Source rule groups 83/360, 32/140. Destination 80/320, 45/180. |
| Reverse Brier loss | pass | 1.99052144211898e-09 | 140 | Ordinary 0.1775297121, sphere 0.1775297101. Source rule groups 80/320, 45/180. Destination 83/360, 32/140. |
| Reverse log loss | pass | 5.29560817419394e-09 | 140 | Ordinary 0.5404420511, sphere 0.5404420458. Source rule groups 80/320, 45/180. Destination 83/360, 32/140. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21745

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: both [true rotation time above the calibration median] and [a biased equilibrium input]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.51867950798357e-07 | 48 | Ordinary 0.2454192997, sphere 0.2454191479. Source rule groups 266/452, 31/48. Destination 250/444, 35/56. |
| Forward log loss | pass | 3.25355512531544e-07 | 48 | Ordinary 0.6839686307, sphere 0.6839683054. Source rule groups 266/452, 31/48. Destination 250/444, 35/56. |
| Reverse Brier loss | pass | 1.39897462672622e-06 | 48 | Ordinary 0.2415556212, sphere 0.2415542223. Source rule groups 250/444, 35/56. Destination 266/452, 31/48. |
| Reverse log loss | pass | 2.90329148022739e-06 | 48 | Ordinary 0.6761689513, sphere 0.676166048. Source rule groups 250/444, 35/56. Destination 266/452, 31/48. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21750

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: both [true rotation time above the calibration median] and [a biased equilibrium input]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.34113794287039e-05 | 48 | Ordinary 0.1878100509, sphere 0.1878534623. Source rule groups 110/452, 5/48. Destination 113/444, 12/56. |
| Forward log loss | fail | -0.000153584519101635 | 48 | Ordinary 0.5632962562, sphere 0.5634498407. Source rule groups 110/452, 5/48. Destination 113/444, 12/56. |
| Reverse Brier loss | pass | 4.56712865651299e-06 | 48 | Ordinary 0.1771393599, sphere 0.1771347927. Source rule groups 113/444, 12/56. Destination 110/452, 5/48. |
| Reverse log loss | pass | 1.27016710932404e-05 | 48 | Ordinary 0.5393786099, sphere 0.5393659082. Source rule groups 113/444, 12/56. Destination 110/452, 5/48. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21755

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: both [true association rate above the calibration median] and [a biased equilibrium input]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000155747459579553 | 48 | Ordinary 0.240018443, sphere 0.2398626956. Source rule groups 259/452, 38/48. Destination 237/444, 48/56. |
| Forward log loss | pass | 0.000365774806027397 | 48 | Ordinary 0.6723095646, sphere 0.6719437897. Source rule groups 259/452, 38/48. Destination 237/444, 48/56. |
| Reverse Brier loss | pass | 0.000163626854879806 | 48 | Ordinary 0.2380564912, sphere 0.2378928644. Source rule groups 237/444, 48/56. Destination 259/452, 38/48. |
| Reverse log loss | pass | 0.000401647571202646 | 48 | Ordinary 0.6685321007, sphere 0.6681304531. Source rule groups 237/444, 48/56. Destination 259/452, 38/48. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21760

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: both [true association rate above the calibration median] and [a biased equilibrium input]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 7.06325374168482e-05 | 48 | Ordinary 0.1860353815, sphere 0.185964749. Source rule groups 111/452, 4/48. Destination 119/444, 6/56. |
| Forward log loss | pass | 0.000267744011364202 | 48 | Ordinary 0.557750712, sphere 0.557482968. Source rule groups 111/452, 4/48. Destination 119/444, 6/56. |
| Reverse Brier loss | pass | 9.74755587281884e-05 | 48 | Ordinary 0.1759310385, sphere 0.175833563. Source rule groups 119/444, 6/56. Destination 111/452, 4/48. |
| Reverse log loss | pass | 0.000329652641892775 | 48 | Ordinary 0.5356975295, sphere 0.5353678769. Source rule groups 119/444, 6/56. Destination 111/452, 4/48. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21765

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.29939807294688e-06 | 200 | Ordinary 0.2470392338, sphere 0.2470415332. Source rule groups 109/200, 188/300. Destination 120/200, 165/300. |
| Forward log loss | fail | -4.96370110669719e-06 | 200 | Ordinary 0.6873352027, sphere 0.6873401664. Source rule groups 109/200, 188/300. Destination 120/200, 165/300. |
| Reverse Brier loss | fail | -2.40852332633601e-07 | 200 | Ordinary 0.2428720922, sphere 0.2428723331. Source rule groups 120/200, 165/300. Destination 109/200, 188/300. |
| Reverse log loss | fail | -5.25243955773469e-07 | 200 | Ordinary 0.6788593754, sphere 0.6788599007. Source rule groups 120/200, 165/300. Destination 109/200, 188/300. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21770

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: at least one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -7.54823584159237e-06 | 200 | Ordinary 0.1879519584, sphere 0.1879595066. Source rule groups 39/200, 76/300. Destination 49/200, 76/300. |
| Forward log loss | fail | -2.21525510984977e-05 | 200 | Ordinary 0.5636264437, sphere 0.5636485962. Source rule groups 39/200, 76/300. Destination 49/200, 76/300. |
| Reverse Brier loss | pass | 1.26108127496138e-07 | 200 | Ordinary 0.1774238756, sphere 0.1774237495. Source rule groups 49/200, 76/300. Destination 39/200, 76/300. |
| Reverse log loss | pass | 3.37824137774945e-07 | 200 | Ordinary 0.5401595386, sphere 0.5401592008. Source rule groups 49/200, 76/300. Destination 39/200, 76/300. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21775

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.23482387513751e-05 | 110 | Ordinary 0.2459011991, sphere 0.2459135473. Source rule groups 56/130, 241/370. Destination 58/110, 227/390. |
| Forward log loss | fail | -2.6410880223704e-05 | 110 | Ordinary 0.6850295098, sphere 0.6850559207. Source rule groups 56/130, 241/370. Destination 58/110, 227/390. |
| Reverse Brier loss | fail | -2.12673600413771e-06 | 110 | Ordinary 0.2396210253, sphere 0.239623152. Source rule groups 58/110, 227/390. Destination 56/130, 241/370. |
| Reverse log loss | fail | -4.27629025501197e-06 | 110 | Ordinary 0.6722411456, sphere 0.6722454219. Source rule groups 58/110, 227/390. Destination 56/130, 241/370. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21780

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: at least one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.84880659690012e-05 | 110 | Ordinary 0.1903009085, sphere 0.1902724204. Source rule groups 42/130, 73/370. Destination 21/110, 104/390. |
| Forward log loss | pass | 6.24977512834191e-05 | 110 | Ordinary 0.5700438632, sphere 0.5699813654. Source rule groups 42/130, 73/370. Destination 21/110, 104/390. |
| Reverse Brier loss | fail | -3.03473292304901e-05 | 110 | Ordinary 0.1795138813, sphere 0.1795442287. Source rule groups 21/110, 104/390. Destination 42/130, 73/370. |
| Reverse log loss | fail | -8.90890703740821e-05 | 110 | Ordinary 0.5458543539, sphere 0.5459434429. Source rule groups 21/110, 104/390. Destination 42/130, 73/370. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21785

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 7.19898225036986e-05 | 110 | Ordinary 0.2316682179, sphere 0.2315962281. Source rule groups 45/130, 252/370. Destination 34/110, 251/390. |
| Forward log loss | pass | 0.000145334346937198 | 110 | Ordinary 0.6560265448, sphere 0.6558812104. Source rule groups 45/130, 252/370. Destination 34/110, 251/390. |
| Reverse Brier loss | pass | 0.000136983024913356 | 110 | Ordinary 0.2259991012, sphere 0.2258621182. Source rule groups 34/110, 251/390. Destination 45/130, 252/370. |
| Reverse log loss | pass | 0.000280243209691777 | 110 | Ordinary 0.6446176999, sphere 0.6443374567. Source rule groups 34/110, 251/390. Destination 45/130, 252/370. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21790

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: at least one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse log loss. Failed — Forward Brier loss, Forward log loss, Reverse Brier loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000105754028559418 | 110 | Ordinary 0.1830150759, sphere 0.1831208299. Source rule groups 46/130, 69/370. Destination 46/110, 79/390. |
| Forward log loss | fail | -0.000253484282625061 | 110 | Ordinary 0.5505185967, sphere 0.550772081. Source rule groups 46/130, 69/370. Destination 46/110, 79/390. |
| Reverse Brier loss | fail | -2.98519853694779e-06 | 110 | Ordinary 0.1730155578, sphere 0.173018543. Source rule groups 46/110, 79/390. Destination 46/130, 69/370. |
| Reverse log loss | pass | 8.85853047816187e-06 | 110 | Ordinary 0.5287713728, sphere 0.5287625143. Source rule groups 46/110, 79/390. Destination 46/130, 69/370. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 1 and UAD sphere coordinates (0, 0.246153846153846, -0.969230769230769).

## Phase 21795

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.19661908258017e-05 | 200 | Ordinary 0.2398491143, sphere 0.2398610805. Source rule groups 93/200, 204/300. Destination 94/200, 191/300. |
| Forward log loss | fail | -2.40382216299961e-05 | 200 | Ordinary 0.6725604902, sphere 0.6725845284. Source rule groups 93/200, 204/300. Destination 94/200, 191/300. |
| Reverse Brier loss | pass | 1.75030676834165e-05 | 200 | Ordinary 0.2348342424, sphere 0.2348167393. Source rule groups 94/200, 191/300. Destination 93/200, 204/300. |
| Reverse log loss | pass | 3.69411406010434e-05 | 200 | Ordinary 0.6624482985, sphere 0.6624113573. Source rule groups 94/200, 191/300. Destination 93/200, 204/300. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21800

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: at least one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -6.79987783179792e-05 | 200 | Ordinary 0.1839440907, sphere 0.1840120894. Source rule groups 69/200, 46/300. Destination 66/200, 59/300. |
| Forward log loss | fail | -0.000172704630819975 | 200 | Ordinary 0.5528148479, sphere 0.5529875526. Source rule groups 69/200, 46/300. Destination 66/200, 59/300. |
| Reverse Brier loss | pass | 1.08847972876136e-05 | 200 | Ordinary 0.1724675534, sphere 0.1724566686. Source rule groups 66/200, 59/300. Destination 69/200, 46/300. |
| Reverse log loss | pass | 4.76375831777176e-05 | 200 | Ordinary 0.5269811781, sphere 0.5269335405. Source rule groups 66/200, 59/300. Destination 69/200, 46/300. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21805

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: at least one of [strong spectral masking] and [true rotation time above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.26813069160725e-05 | 176 | Ordinary 0.2387112135, sphere 0.2386885322. Source rule groups 143/208, 154/292. Destination 126/176, 159/324. |
| Forward log loss | pass | 5.10045675264914e-05 | 176 | Ordinary 0.6700133606, sphere 0.6699623561. Source rule groups 143/208, 154/292. Destination 126/176, 159/324. |
| Reverse Brier loss | pass | 6.08173160231429e-05 | 176 | Ordinary 0.2357924683, sphere 0.235731651. Source rule groups 126/176, 159/324. Destination 143/208, 154/292. |
| Reverse log loss | pass | 0.000132543051571843 | 176 | Ordinary 0.6641928668, sphere 0.6640603237. Source rule groups 126/176, 159/324. Destination 143/208, 154/292. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21810

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: at least one of [strong spectral masking] and [true rotation time above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.63112490583484e-05 | 176 | Ordinary 0.1839722985, sphere 0.1839559873. Source rule groups 35/208, 80/292. Destination 23/176, 102/324. |
| Forward log loss | pass | 6.34230744211983e-05 | 176 | Ordinary 0.5523035176, sphere 0.5522400945. Source rule groups 35/208, 80/292. Destination 23/176, 102/324. |
| Reverse Brier loss | pass | 6.96634553460085e-05 | 176 | Ordinary 0.1746596116, sphere 0.1745899482. Source rule groups 23/176, 102/324. Destination 35/208, 80/292. |
| Reverse log loss | pass | 0.000221917982402564 | 176 | Ordinary 0.5322838162, sphere 0.5320618982. Source rule groups 23/176, 102/324. Destination 35/208, 80/292. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21815

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: at least one of [strong spectral masking] and [true association rate above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.59581911157725e-07 | 176 | Ordinary 0.2453494189, sphere 0.2453495785. Source rule groups 122/208, 175/292. Destination 87/176, 198/324. |
| Forward log loss | fail | -3.29581823055314e-07 | 176 | Ordinary 0.6838259032, sphere 0.6838262328. Source rule groups 122/208, 175/292. Destination 87/176, 198/324. |
| Reverse Brier loss | pass | 4.99563132871916e-06 | 176 | Ordinary 0.2424042447, sphere 0.2423992491. Source rule groups 87/176, 198/324. Destination 122/208, 175/292. |
| Reverse log loss | pass | 1.00812278522877e-05 | 176 | Ordinary 0.6778775131, sphere 0.6778674319. Source rule groups 87/176, 198/324. Destination 122/208, 175/292. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21820

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: at least one of [strong spectral masking] and [true association rate above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -8.29705175134365e-06 | 176 | Ordinary 0.1884253316, sphere 0.1884336286. Source rule groups 41/208, 74/292. Destination 48/176, 77/324. |
| Forward log loss | fail | -2.47740113555883e-05 | 176 | Ordinary 0.5649656744, sphere 0.5649904484. Source rule groups 41/208, 74/292. Destination 48/176, 77/324. |
| Reverse Brier loss | pass | 4.34028097745509e-06 | 176 | Ordinary 0.178141577, sphere 0.1781372367. Source rule groups 48/176, 77/324. Destination 41/208, 74/292. |
| Reverse log loss | pass | 1.11855622609847e-05 | 176 | Ordinary 0.5420485762, sphere 0.5420373907. Source rule groups 48/176, 77/324. Destination 41/208, 74/292. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21825

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.62690586548442e-05 | 120 | Ordinary 0.2402719168, sphere 0.2402881858. Source rule groups 71/160, 226/340. Destination 50/120, 235/380. |
| Forward log loss | fail | -3.33749889253054e-05 | 120 | Ordinary 0.6734994518, sphere 0.6735328268. Source rule groups 71/160, 226/340. Destination 50/120, 235/380. |
| Reverse Brier loss | pass | 1.33323111418671e-05 | 120 | Ordinary 0.2347368546, sphere 0.2347235223. Source rule groups 50/120, 235/380. Destination 71/160, 226/340. |
| Reverse log loss | pass | 2.74663303222455e-05 | 120 | Ordinary 0.662331545, sphere 0.6623040786. Source rule groups 50/120, 235/380. Destination 71/160, 226/340. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21830

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: at least one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.44060492380527e-05 | 120 | Ordinary 0.1870438817, sphere 0.1870582878. Source rule groups 45/160, 70/340. Destination 38/120, 87/380. |
| Forward log loss | fail | -3.83435463420234e-05 | 120 | Ordinary 0.5611240422, sphere 0.5611623858. Source rule groups 45/160, 70/340. Destination 38/120, 87/380. |
| Reverse Brier loss | pass | 4.68323207666876e-06 | 120 | Ordinary 0.1766622213, sphere 0.176657538. Source rule groups 38/120, 87/380. Destination 45/160, 70/340. |
| Reverse log loss | pass | 1.25292873152105e-05 | 120 | Ordinary 0.5381313653, sphere 0.5381188361. Source rule groups 38/120, 87/380. Destination 45/160, 70/340. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21835

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.09609429110868e-06 | 176 | Ordinary 0.2457326894, sphere 0.2457337855. Source rule groups 118/208, 179/292. Destination 99/176, 186/324. |
| Forward log loss | fail | -2.27632279925505e-06 | 176 | Ordinary 0.6846243917, sphere 0.684626668. Source rule groups 118/208, 179/292. Destination 99/176, 186/324. |
| Reverse Brier loss | pass | 3.01855858364508e-08 | 176 | Ordinary 0.2416465922, sphere 0.241646562. Source rule groups 99/176, 186/324. Destination 118/208, 179/292. |
| Reverse log loss | pass | 6.16297063382731e-08 | 176 | Ordinary 0.6763598372, sphere 0.6763597756. Source rule groups 99/176, 186/324. Destination 118/208, 179/292. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21840

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: at least one of [true rotation time above the calibration median] and [a biased equilibrium input]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.75189001478038e-07 | 176 | Ordinary 0.1883087342, sphere 0.1883091094. Source rule groups 51/208, 64/292. Destination 37/176, 88/324. |
| Forward log loss | fail | -1.1747871508927e-06 | 176 | Ordinary 0.5645966563, sphere 0.5645978311. Source rule groups 51/208, 64/292. Destination 37/176, 88/324. |
| Reverse Brier loss | pass | 2.91929535961577e-07 | 176 | Ordinary 0.1780585059, sphere 0.178058214. Source rule groups 37/176, 88/324. Destination 51/208, 64/292. |
| Reverse log loss | pass | 8.62285520764061e-09 | 176 | Ordinary 0.5418409411, sphere 0.5418409325. Source rule groups 37/176, 88/324. Destination 51/208, 64/292. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21845

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.88765465101004e-06 | 176 | Ordinary 0.2363186303, sphere 0.236324518. Source rule groups 102/208, 195/292. Destination 68/176, 217/324. |
| Forward log loss | fail | -9.31979435614405e-06 | 176 | Ordinary 0.6652326036, sphere 0.6652419234. Source rule groups 102/208, 195/292. Destination 68/176, 217/324. |
| Reverse Brier loss | pass | 3.16164616190051e-05 | 176 | Ordinary 0.2349360593, sphere 0.2349044428. Source rule groups 68/176, 217/324. Destination 102/208, 195/292. |
| Reverse log loss | pass | 6.75303674864125e-05 | 176 | Ordinary 0.6625906598, sphere 0.6625231294. Source rule groups 68/176, 217/324. Destination 102/208, 195/292. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21850

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: at least one of [true association rate above the calibration median] and [a biased equilibrium input]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.09062706075258e-05 | 176 | Ordinary 0.182414765, sphere 0.1824656713. Source rule groups 64/208, 51/292. Destination 69/176, 56/324. |
| Forward log loss | fail | -0.000114609557747447 | 176 | Ordinary 0.548355607, sphere 0.5484702166. Source rule groups 64/208, 51/292. Destination 69/176, 56/324. |
| Reverse Brier loss | pass | 7.7599273444362e-05 | 176 | Ordinary 0.1737024257, sphere 0.1736248265. Source rule groups 69/176, 56/324. Destination 64/208, 51/292. |
| Reverse log loss | pass | 0.000216814671015531 | 176 | Ordinary 0.5300395962, sphere 0.5298227815. Source rule groups 69/176, 56/324. Destination 64/208, 51/292. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21855

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.37467347012532e-05 | 250 | Ordinary 0.2411313504, sphere 0.2411450971. Source rule groups 123/250, 174/250. Destination 125/250, 160/250. |
| Forward log loss | fail | -2.83781008426631e-05 | 250 | Ordinary 0.6751540271, sphere 0.6751824052. Source rule groups 123/250, 174/250. Destination 125/250, 160/250. |
| Reverse Brier loss | pass | 2.0570795822239e-05 | 250 | Ordinary 0.235853795, sphere 0.2358332242. Source rule groups 125/250, 160/250. Destination 123/250, 174/250. |
| Reverse log loss | pass | 4.33345911027283e-05 | 250 | Ordinary 0.6644905028, sphere 0.6644471682. Source rule groups 125/250, 160/250. Destination 123/250, 174/250. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21860

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: exactly one of [concentration span reaching at least 0.5 M] and [strong spectral masking]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.79803089978203e-07 | 250 | Ordinary 0.1875306742, sphere 0.187531054. Source rule groups 59/250, 56/250. Destination 77/250, 48/250. |
| Forward log loss | fail | -1.04965375824495e-06 | 250 | Ordinary 0.5624037303, sphere 0.56240478. Source rule groups 59/250, 56/250. Destination 77/250, 48/250. |
| Reverse Brier loss | pass | 1.85919434964321e-05 | 250 | Ordinary 0.1780181577, sphere 0.1779995658. Source rule groups 77/250, 48/250. Destination 59/250, 56/250. |
| Reverse log loss | pass | 4.5489155893419e-05 | 250 | Ordinary 0.541627195, sphere 0.5415817058. Source rule groups 77/250, 48/250. Destination 59/250, 56/250. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21865

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.33329363580337e-07 | 250 | Ordinary 0.2459065127, sphere 0.245906746. Source rule groups 146/250, 151/250. Destination 148/250, 137/250. |
| Forward log loss | fail | -4.85827487350932e-07 | 250 | Ordinary 0.684980986, sphere 0.6849814718. Source rule groups 146/250, 151/250. Destination 148/250, 137/250. |
| Reverse Brier loss | pass | 7.19054776665562e-07 | 250 | Ordinary 0.2420892516, sphere 0.2420885326. Source rule groups 148/250, 137/250. Destination 146/250, 151/250. |
| Reverse log loss | pass | 1.45993110201026e-06 | 250 | Ordinary 0.6772596362, sphere 0.6772581763. Source rule groups 148/250, 137/250. Destination 146/250, 151/250. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21870

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: exactly one of [concentration span reaching at least 0.5 M] and [true rotation time above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.83690116201318e-06 | 250 | Ordinary 0.1893469629, sphere 0.1893507998. Source rule groups 63/250, 52/250. Destination 47/250, 78/250. |
| Forward log loss | fail | -1.2082458877849e-05 | 250 | Ordinary 0.5675398722, sphere 0.5675519547. Source rule groups 63/250, 52/250. Destination 47/250, 78/250. |
| Reverse Brier loss | pass | 1.34663963803627e-05 | 250 | Ordinary 0.1798423827, sphere 0.1798289164. Source rule groups 47/250, 78/250. Destination 63/250, 52/250. |
| Reverse log loss | pass | 2.21218340352713e-05 | 250 | Ordinary 0.5464854888, sphere 0.546463367. Source rule groups 47/250, 78/250. Destination 63/250, 52/250. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21875

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -8.13159310997236e-08 | 250 | Ordinary 0.245707373, sphere 0.2457074543. Source rule groups 147/250, 150/250. Destination 144/250, 141/250. |
| Forward log loss | fail | -1.68699616720502e-07 | 250 | Ordinary 0.6845675785, sphere 0.6845677472. Source rule groups 147/250, 150/250. Destination 144/250, 141/250. |
| Reverse Brier loss | pass | 6.14996848169458e-08 | 250 | Ordinary 0.2417948753, sphere 0.2417948138. Source rule groups 144/250, 141/250. Destination 147/250, 150/250. |
| Reverse log loss | pass | 1.25368731063169e-07 | 250 | Ordinary 0.6766621688, sphere 0.6766620435. Source rule groups 144/250, 141/250. Destination 147/250, 150/250. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21880

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: exactly one of [concentration span reaching at least 0.5 M] and [true association rate above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.12647372105557e-08 | 250 | Ordinary 0.187841463, sphere 0.1878415042. Source rule groups 57/250, 58/250. Destination 59/250, 66/250. |
| Forward log loss | fail | -1.15909015718785e-07 | 250 | Ordinary 0.5632777575, sphere 0.5632778734. Source rule groups 57/250, 58/250. Destination 59/250, 66/250. |
| Reverse Brier loss | pass | 1.34409745047859e-06 | 250 | Ordinary 0.177551181, sphere 0.1775498369. Source rule groups 59/250, 66/250. Destination 57/250, 58/250. |
| Reverse log loss | pass | 3.56201799200928e-06 | 250 | Ordinary 0.5404920895, sphere 0.5404885274. Source rule groups 59/250, 66/250. Destination 57/250, 58/250. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21885

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.3879100260481e-06 | 250 | Ordinary 0.2445104396, sphere 0.2445138275. Source rule groups 138/250, 159/250. Destination 133/250, 152/250. |
| Forward log loss | fail | -6.97030435869994e-06 | 250 | Ordinary 0.6821016079, sphere 0.6821085782. Source rule groups 138/250, 159/250. Destination 133/250, 152/250. |
| Reverse Brier loss | pass | 3.12233278657037e-06 | 250 | Ordinary 0.2405185781, sphere 0.2405154558. Source rule groups 133/250, 152/250. Destination 138/250, 159/250. |
| Reverse log loss | pass | 6.44597378007816e-06 | 250 | Ordinary 0.6740478889, sphere 0.674041443. Source rule groups 133/250, 152/250. Destination 138/250, 159/250. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21890

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: exactly one of [concentration span reaching at least 0.5 M] and [a biased equilibrium input]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.95544664338132e-05 | 250 | Ordinary 0.1875919749, sphere 0.1876115293. Source rule groups 70/250, 45/250. Destination 67/250, 58/250. |
| Forward log loss | fail | -5.765070107977e-05 | 250 | Ordinary 0.5626775345, sphere 0.5627351852. Source rule groups 70/250, 45/250. Destination 67/250, 58/250. |
| Reverse Brier loss | pass | 2.22740208893901e-06 | 250 | Ordinary 0.1767144007, sphere 0.1767121733. Source rule groups 67/250, 58/250. Destination 70/250, 45/250. |
| Reverse log loss | pass | 6.21219654239891e-06 | 250 | Ordinary 0.5382597429, sphere 0.5382535307. Source rule groups 67/250, 58/250. Destination 70/250, 45/250. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21895

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.45663747625125e-10 | 232 | Ordinary 0.2456589881, sphere 0.2456589885. Source rule groups 152/256, 145/244. Destination 128/232, 157/268. |
| Forward log loss | fail | -7.16434134240274e-10 | 232 | Ordinary 0.6844669432, sphere 0.6844669439. Source rule groups 152/256, 145/244. Destination 128/232, 157/268. |
| Reverse Brier loss | pass | 5.09043492552541e-07 | 232 | Ordinary 0.2418579986, sphere 0.2418574895. Source rule groups 128/232, 157/268. Destination 152/256, 145/244. |
| Reverse log loss | pass | 1.03639303716818e-06 | 232 | Ordinary 0.6767890577, sphere 0.6767880213. Source rule groups 128/232, 157/268. Destination 152/256, 145/244. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21900

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: exactly one of [strong spectral masking] and [true rotation time above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.8087585492137e-05 | 232 | Ordinary 0.1871911109, sphere 0.1872191985. Source rule groups 73/256, 42/244. Destination 65/232, 60/268. |
| Forward log loss | fail | -8.22932760378148e-05 | 232 | Ordinary 0.5615841014, sphere 0.5616663947. Source rule groups 73/256, 42/244. Destination 65/232, 60/268. |
| Reverse Brier loss | pass | 4.78562422173701e-06 | 232 | Ordinary 0.1761980918, sphere 0.1761933062. Source rule groups 65/232, 60/268. Destination 73/256, 42/244. |
| Reverse log loss | pass | 1.37600756739964e-05 | 232 | Ordinary 0.5368745532, sphere 0.5368607931. Source rule groups 65/232, 60/268. Destination 73/256, 42/244. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21905

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: exactly one of [strong spectral masking] and [true association rate above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.45807695756672e-05 | 232 | Ordinary 0.235661806, sphere 0.2356472252. Source rule groups 133/256, 164/244. Destination 94/232, 191/268. |
| Forward log loss | pass | 3.41943774763154e-05 | 232 | Ordinary 0.663747849, sphere 0.6637136546. Source rule groups 133/256, 164/244. Destination 94/232, 191/268. |
| Reverse Brier loss | pass | 4.12319776639247e-05 | 232 | Ordinary 0.2363404532, sphere 0.2362992212. Source rule groups 94/232, 191/268. Destination 133/256, 164/244. |
| Reverse log loss | pass | 9.06190313902933e-05 | 232 | Ordinary 0.6653245251, sphere 0.665233906. Source rule groups 94/232, 191/268. Destination 133/256, 164/244. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21910

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: exactly one of [strong spectral masking] and [true association rate above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.11619441424404e-05 | 232 | Ordinary 0.1848725892, sphere 0.1848837511. Source rule groups 71/256, 44/244. Destination 77/232, 48/268. |
| Forward log loss | fail | -2.29265904488907e-05 | 232 | Ordinary 0.5549843695, sphere 0.555007296. Source rule groups 71/256, 44/244. Destination 77/232, 48/268. |
| Reverse Brier loss | pass | 4.74006860042564e-05 | 232 | Ordinary 0.1754519944, sphere 0.1754045937. Source rule groups 77/232, 48/268. Destination 71/256, 44/244. |
| Reverse log loss | pass | 0.000133936165670145 | 232 | Ordinary 0.5346866228, sphere 0.5345526867. Source rule groups 77/232, 48/268. Destination 71/256, 44/244. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21915

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.53374580982402e-05 | 200 | Ordinary 0.2458197775, sphere 0.2458451149. Source rule groups 160/300, 137/200. Destination 167/300, 118/200. |
| Forward log loss | fail | -5.48028996412153e-05 | 200 | Ordinary 0.6848679507, sphere 0.6849227536. Source rule groups 160/300, 137/200. Destination 167/300, 118/200. |
| Reverse Brier loss | pass | 1.13018464745207e-06 | 200 | Ordinary 0.2406121545, sphere 0.2406110244. Source rule groups 167/300, 118/200. Destination 160/300, 137/200. |
| Reverse log loss | pass | 2.32337886263423e-06 | 200 | Ordinary 0.6742457075, sphere 0.6742433841. Source rule groups 167/300, 118/200. Destination 160/300, 137/200. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21920

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: exactly one of [true rotation time above the calibration median] and [true association rate above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.71592814824118e-06 | 200 | Ordinary 0.1870737587, sphere 0.1870784746. Source rule groups 77/300, 38/200. Destination 83/300, 42/200. |
| Forward log loss | fail | -1.27167671152284e-05 | 200 | Ordinary 0.5611365113, sphere 0.5611492281. Source rule groups 77/300, 38/200. Destination 83/300, 42/200. |
| Reverse Brier loss | pass | 1.04111667000029e-05 | 200 | Ordinary 0.1767366406, sphere 0.1767262294. Source rule groups 83/300, 42/200. Destination 77/300, 38/200. |
| Reverse log loss | pass | 2.90882739102383e-05 | 200 | Ordinary 0.5382735352, sphere 0.538244447. Source rule groups 83/300, 42/200. Destination 77/300, 38/200. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21925

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.71706664364924e-07 | 232 | Ordinary 0.2458136674, sphere 0.2458140391. Source rule groups 149/256, 148/244. Destination 134/232, 151/268. |
| Forward log loss | fail | -7.73136456966306e-07 | 232 | Ordinary 0.6847890723, sphere 0.6847898454. Source rule groups 149/256, 148/244. Destination 134/232, 151/268. |
| Reverse Brier loss | pass | 7.65687733772502e-08 | 232 | Ordinary 0.2418323961, sphere 0.2418323195. Source rule groups 134/232, 151/268. Destination 149/256, 148/244. |
| Reverse log loss | pass | 1.56043780896731e-07 | 232 | Ordinary 0.6767386366, sphere 0.6767384806. Source rule groups 134/232, 151/268. Destination 149/256, 148/244. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21930

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: exactly one of [true rotation time above the calibration median] and [a biased equilibrium input]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.09796865996326e-06 | 232 | Ordinary 0.187466182, sphere 0.1874672799. Source rule groups 56/256, 59/244. Destination 49/232, 76/268. |
| Forward log loss | fail | -3.01001172664517e-06 | 232 | Ordinary 0.5622262731, sphere 0.5622292831. Source rule groups 56/256, 59/244. Destination 49/232, 76/268. |
| Reverse Brier loss | pass | 7.78562199416077e-06 | 232 | Ordinary 0.1773708929, sphere 0.1773631073. Source rule groups 49/232, 76/268. Destination 56/256, 59/244. |
| Reverse log loss | pass | 2.07886154444115e-05 | 232 | Ordinary 0.5399739052, sphere 0.5399531166. Source rule groups 49/232, 76/268. Destination 56/256, 59/244. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21935

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.22521058068737e-06 | 232 | Ordinary 0.2432288349, sphere 0.2432320601. Source rule groups 140/256, 157/244. Destination 116/232, 169/268. |
| Forward log loss | fail | -6.42552895457893e-06 | 232 | Ordinary 0.6794471692, sphere 0.6794535947. Source rule groups 140/256, 157/244. Destination 116/232, 169/268. |
| Reverse Brier loss | pass | 9.07244834616461e-06 | 232 | Ordinary 0.2398286499, sphere 0.2398195774. Source rule groups 116/232, 169/268. Destination 140/256, 157/244. |
| Reverse log loss | pass | 1.88250439114857e-05 | 232 | Ordinary 0.6726201267, sphere 0.6726013017. Source rule groups 116/232, 169/268. Destination 140/256, 157/244. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21940

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: exactly one of [true association rate above the calibration median] and [a biased equilibrium input]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -7.25213937249891e-06 | 232 | Ordinary 0.1857960963, sphere 0.1858033484. Source rule groups 68/256, 47/244. Destination 75/232, 50/268. |
| Forward log loss | fail | -1.69288668422363e-05 | 232 | Ordinary 0.5575587062, sphere 0.5575756351. Source rule groups 68/256, 47/244. Destination 75/232, 50/268. |
| Reverse Brier loss | pass | 3.61356499737064e-05 | 232 | Ordinary 0.1763507536, sphere 0.176314618. Source rule groups 75/232, 50/268. Destination 68/256, 47/244. |
| Reverse log loss | pass | 9.83056744836563e-05 | 232 | Ordinary 0.5371244014, sphere 0.5370260957. Source rule groups 75/232, 50/268. Destination 68/256, 47/244. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21945

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000494292365838533 | 200 | Ordinary 0.2188049955, sphere 0.2183107031. Source rule groups 126/300, 171/200. Destination 127/300, 158/200. |
| Forward log loss | pass | 0.00125550320676671 | 200 | Ordinary 0.6275006071, sphere 0.6262451038. Source rule groups 126/300, 171/200. Destination 127/300, 158/200. |
| Reverse Brier loss | pass | 0.000720490110180799 | 200 | Ordinary 0.2116429839, sphere 0.2109224938. Source rule groups 127/300, 158/200. Destination 126/300, 171/200. |
| Reverse log loss | pass | 0.00165949165194434 | 200 | Ordinary 0.6135109204, sphere 0.6118514288. Source rule groups 127/300, 158/200. Destination 126/300, 171/200. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21950

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: [concentration span reaching at least 0.5 M] with [strong spectral masking] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000285108834217757 | 200 | Ordinary 0.175171493, sphere 0.1748863842. Source rule groups 99/300, 16/200. Destination 108/300, 17/200. |
| Forward log loss | pass | 0.00128683449925948 | 200 | Ordinary 0.5262863556, sphere 0.5249995211. Source rule groups 99/300, 16/200. Destination 108/300, 17/200. |
| Reverse Brier loss | pass | 0.000534701407274379 | 200 | Ordinary 0.1656135637, sphere 0.1650788622. Source rule groups 108/300, 17/200. Destination 99/300, 16/200. |
| Reverse log loss | pass | 0.00199907745883066 | 200 | Ordinary 0.5063074314, sphere 0.5043083539. Source rule groups 108/300, 17/200. Destination 99/300, 16/200. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21955

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.34223391301636e-06 | 110 | Ordinary 0.2431646777, sphere 0.2431670199. Source rule groups 202/370, 95/130. Destination 212/390, 73/110. |
| Forward log loss | fail | -4.57804356301938e-06 | 110 | Ordinary 0.6792695735, sphere 0.6792741515. Source rule groups 202/370, 95/130. Destination 212/390, 73/110. |
| Reverse Brier loss | pass | 3.10070321568046e-05 | 110 | Ordinary 0.2381008206, sphere 0.2380698135. Source rule groups 212/390, 73/110. Destination 202/370, 95/130. |
| Reverse log loss | pass | 6.55874771624543e-05 | 110 | Ordinary 0.669025363, sphere 0.6689597755. Source rule groups 212/390, 73/110. Destination 202/370, 95/130. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21960

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: [concentration span reaching at least 0.5 M] with [true rotation time above the calibration median] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -9.18303356020611e-06 | 110 | Ordinary 0.1861631162, sphere 0.1861722992. Source rule groups 100/370, 15/130. Destination 106/390, 19/110. |
| Forward log loss | fail | -2.46672191855923e-05 | 110 | Ordinary 0.5584769771, sphere 0.5585016444. Source rule groups 100/370, 15/130. Destination 106/390, 19/110. |
| Reverse Brier loss | pass | 6.01243855510025e-05 | 110 | Ordinary 0.175024038, sphere 0.1749639136. Source rule groups 106/390, 19/110. Destination 100/370, 15/130. |
| Reverse log loss | pass | 0.000180040646934443 | 110 | Ordinary 0.5334570579, sphere 0.5332770173. Source rule groups 106/390, 19/110. Destination 100/370, 15/130. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21965

Identification of ion-pair lifetimes. Outcome: ordinary lifetime recovery within a factor of two. Rule: [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -6.69535447037073e-06 | 110 | Ordinary 0.2469062603, sphere 0.2469129556. Source rule groups 214/370, 83/130. Destination 232/390, 53/110. |
| Forward log loss | fail | -1.4155659082471e-05 | 110 | Ordinary 0.6870753322, sphere 0.6870894879. Source rule groups 214/370, 83/130. Destination 232/390, 53/110. |
| Reverse Brier loss | pass | 5.75596410187784e-06 | 110 | Ordinary 0.2437734899, sphere 0.2437677339. Source rule groups 232/390, 53/110. Destination 214/370, 83/130. |
| Reverse log loss | pass | 1.15355915805138e-05 | 110 | Ordinary 0.6806542708, sphere 0.6806427352. Source rule groups 232/390, 53/110. Destination 214/370, 83/130. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? ordinary lifetime recovery within a factor of two. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21970

Identification of ion-pair lifetimes. Outcome: an unresolved spherical lifetime fit. Rule: [concentration span reaching at least 0.5 M] with [true association rate above the calibration median] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -9.62387459696457e-06 | 110 | Ordinary 0.1883783295, sphere 0.1883879534. Source rule groups 90/370, 25/130. Destination 93/390, 32/110. |
| Forward log loss | fail | -2.87446566830107e-05 | 110 | Ordinary 0.5648384123, sphere 0.564867157. Source rule groups 90/370, 25/130. Destination 93/390, 32/110. |
| Reverse Brier loss | pass | 1.07052044865386e-05 | 110 | Ordinary 0.1782392423, sphere 0.1782285371. Source rule groups 93/390, 32/110. Destination 90/370, 25/130. |
| Reverse log loss | pass | 2.70704150768797e-05 | 110 | Ordinary 0.5422753189, sphere 0.5422482485. Source rule groups 93/390, 32/110. Destination 90/370, 25/130. |

**Who** supplied the observations? Identification of ion-pair lifetimes. **What** was tested? an unresolved spherical lifetime fit. **Where** can the source be traced? `results/pair_lifetime/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Odd simulation draw IDs calibrate and even draw IDs evaluate. Known generative parameters are available only in these simulations. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).
