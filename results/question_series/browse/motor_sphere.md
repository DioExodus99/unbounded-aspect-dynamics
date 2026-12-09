# Rotary-pump movement · Spherical versus ordinary pooling

Every heading opens one four-test series. Score means ordinary loss minus spherical loss.

## Phase 20875

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: both [at least one water contact] and [a contact state at least ten samples old]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.07318516980476e-05 | 85 | Ordinary 0.08273616386, sphere 0.08277689571. Source rule groups 12/217, 0/132. Destination 58/566, 0/85. |
| Forward log loss | fail | -0.000139543047350643 | 85 | Ordinary 0.3130962305, sphere 0.3132357736. Source rule groups 12/217, 0/132. Destination 58/566, 0/85. |
| Reverse Brier loss | pass | 0.000384572858072967 | 85 | Ordinary 0.0343984489, sphere 0.03401387604. Source rule groups 58/566, 0/85. Destination 12/217, 0/132. |
| Reverse log loss | pass | 0.00476824070507087 | 85 | Ordinary 0.1585033086, sphere 0.1537350679. Source rule groups 58/566, 0/85. Destination 12/217, 0/132. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20880

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: both [at least one water contact] and [a contact state at least ten samples old]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.10540686460081e-06 | 85 | Ordinary 0.2470520383, sphere 0.2470551437. Source rule groups 144/217, 92/132. Destination 337/566, 50/85. |
| Forward log loss | fail | -7.08001568350269e-06 | 85 | Ordinary 0.6882933953, sphere 0.6883004753. Source rule groups 144/217, 92/132. Destination 337/566, 50/85. |
| Reverse Brier loss | pass | 1.94417455884333e-07 | 85 | Ordinary 0.2258955518, sphere 0.2258953574. Source rule groups 337/566, 50/85. Destination 144/217, 92/132. |
| Reverse log loss | pass | 4.02108305208593e-07 | 85 | Ordinary 0.6444736603, sphere 0.6444732582. Source rule groups 337/566, 50/85. Destination 144/217, 92/132. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20885

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: both [at least one water contact] and [a motor angle of at least 25°]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward log loss, Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.76158444688746e-05 | 145 | Ordinary 0.08203296616, sphere 0.08207058201. Source rule groups 0/145, 12/204. Destination 0/261, 58/390. |
| Forward log loss | pass | 0.000654220499194003 | 145 | Ordinary 0.3030945878, sphere 0.3024403673. Source rule groups 0/145, 12/204. Destination 0/261, 58/390. |
| Reverse Brier loss | pass | 0.000615000453519227 | 145 | Ordinary 0.03539759762, sphere 0.03478259717. Source rule groups 0/261, 58/390. Destination 0/145, 12/204. |
| Reverse log loss | pass | 0.00740146503338251 | 145 | Ordinary 0.1626034097, sphere 0.1552019446. Source rule groups 0/261, 58/390. Destination 0/145, 12/204. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 13 and UAD sphere coordinates (0.197530864197531, 0.790123456790123, -0.580246913580247).

## Phase 20890

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: both [at least one water contact] and [a motor angle of at least 25°]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.25834595838004e-06 | 145 | Ordinary 0.2471991862, sphere 0.2472034445. Source rule groups 101/145, 135/204. Destination 164/261, 223/390. |
| Forward log loss | fail | -9.7244099573901e-06 | 145 | Ordinary 0.6886340684, sphere 0.6886437928. Source rule groups 101/145, 135/204. Destination 164/261, 223/390. |
| Reverse Brier loss | pass | 6.69749376053241e-06 | 145 | Ordinary 0.2253168919, sphere 0.2253101944. Source rule groups 164/261, 223/390. Destination 101/145, 135/204. |
| Reverse log loss | pass | 1.39951522428738e-05 | 145 | Ordinary 0.6432472602, sphere 0.6432332651. Source rule groups 164/261, 223/390. Destination 101/145, 135/204. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20895

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: both [two or more protein contacts] and [a contact state at least ten samples old]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward log loss, Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -9.87008585913024e-05 | 173 | Ordinary 0.08137963974, sphere 0.0814783406. Source rule groups 12/176, 0/173. Destination 58/368, 0/283. |
| Forward log loss | pass | 0.000330836257847189 | 173 | Ordinary 0.2959130108, sphere 0.2955821745. Source rule groups 12/176, 0/173. Destination 58/368, 0/283. |
| Reverse Brier loss | pass | 0.000716978046231734 | 173 | Ordinary 0.03465534475, sphere 0.0339383667. Source rule groups 58/368, 0/283. Destination 12/176, 0/173. |
| Reverse log loss | pass | 0.00882039092260328 | 173 | Ordinary 0.1572304094, sphere 0.1484100185. Source rule groups 58/368, 0/283. Destination 12/176, 0/173. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 13 and UAD sphere coordinates (0.197530864197531, 0.790123456790123, -0.580246913580247).

## Phase 20900

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: both [two or more protein contacts] and [a contact state at least ten samples old]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.83562831304907e-07 | 173 | Ordinary 0.247798549, sphere 0.2477990325. Source rule groups 120/176, 116/173. Destination 213/368, 174/283. |
| Forward log loss | fail | -1.10408846210053e-06 | 173 | Ordinary 0.6899846419, sphere 0.689985746. Source rule groups 120/176, 116/173. Destination 213/368, 174/283. |
| Reverse Brier loss | pass | 2.50870101178857e-06 | 173 | Ordinary 0.2256696651, sphere 0.2256671564. Source rule groups 213/368, 174/283. Destination 120/176, 116/173. |
| Reverse log loss | pass | 5.21477253989655e-06 | 173 | Ordinary 0.6439956046, sphere 0.6439903899. Source rule groups 213/368, 174/283. Destination 120/176, 116/173. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20905

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.58542423595154e-05 | 104 | Ordinary 0.08248973004, sphere 0.08254558428. Source rule groups 12/203, 0/146. Destination 58/547, 0/104. |
| Forward log loss | fail | -0.000182974541346748 | 104 | Ordinary 0.3101198443, sphere 0.3103028188. Source rule groups 12/203, 0/146. Destination 58/547, 0/104. |
| Reverse Brier loss | pass | 0.000445249711537428 | 104 | Ordinary 0.03417545976, sphere 0.03373021005. Source rule groups 58/547, 0/104. Destination 12/203, 0/146. |
| Reverse log loss | pass | 0.00563054143980649 | 104 | Ordinary 0.1566198789, sphere 0.1509893374. Source rule groups 58/547, 0/104. Destination 12/203, 0/146. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20910

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.09730555117416e-07 | 104 | Ordinary 0.2478547145, sphere 0.2478549242. Source rule groups 138/203, 98/146. Destination 323/547, 64/104. |
| Forward log loss | fail | -4.78878328435961e-07 | 104 | Ordinary 0.6901115487, sphere 0.6901120276. Source rule groups 138/203, 98/146. Destination 323/547, 64/104. |
| Reverse Brier loss | pass | 1.29438157128736e-06 | 104 | Ordinary 0.2252542031, sphere 0.2252529087. Source rule groups 323/547, 64/104. Destination 138/203, 98/146. |
| Reverse log loss | pass | 2.70498767351857e-06 | 104 | Ordinary 0.6431391804, sphere 0.6431364754. Source rule groups 323/547, 64/104. Destination 138/203, 98/146. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20915

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: both [a contact state at least ten samples old] and [water fraction q of at least one half]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.88374408139208e-05 | 65 | Ordinary 0.08311041655, sphere 0.08312925399. Source rule groups 12/245, 0/104. Destination 58/586, 0/65. |
| Forward log loss | fail | -2.66595895629385e-05 | 65 | Ordinary 0.3177061681, sphere 0.3177328277. Source rule groups 12/245, 0/104. Destination 58/586, 0/65. |
| Reverse Brier loss | pass | 0.000283157715152985 | 65 | Ordinary 0.03487203996, sphere 0.03458888224. Source rule groups 58/586, 0/65. Destination 12/245, 0/104. |
| Reverse log loss | pass | 0.00339982577242304 | 65 | Ordinary 0.1623241052, sphere 0.1589242794. Source rule groups 58/586, 0/65. Destination 12/245, 0/104. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20920

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: both [a contact state at least ten samples old] and [water fraction q of at least one half]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.00459205937264e-06 | 65 | Ordinary 0.2472537926, sphere 0.2472547972. Source rule groups 164/245, 72/104. Destination 347/586, 40/65. |
| Forward log loss | fail | -2.29224850767373e-06 | 65 | Ordinary 0.6887439907, sphere 0.688746283. Source rule groups 164/245, 72/104. Destination 347/586, 40/65. |
| Reverse Brier loss | pass | 1.095070349455e-06 | 65 | Ordinary 0.2252414641, sphere 0.225240369. Source rule groups 347/586, 40/65. Destination 164/245, 72/104. |
| Reverse log loss | pass | 2.28864212492574e-06 | 65 | Ordinary 0.6431136231, sphere 0.6431113345. Source rule groups 347/586, 40/65. Destination 164/245, 72/104. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20925

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: at least one of [at least one water contact] and [a contact state at least ten samples old]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 3 | Source rule groups 0/4, 12/345. Destination 0/3, 58/648. |
| Forward log loss | insufficient | — | 3 | Source rule groups 0/4, 12/345. Destination 0/3, 58/648. |
| Reverse Brier loss | insufficient | — | 3 | Source rule groups 0/3, 58/648. Destination 0/4, 12/345. |
| Reverse log loss | insufficient | — | 3 | Source rule groups 0/3, 58/648. Destination 0/4, 12/345. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 20930

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: at least one of [at least one water contact] and [a contact state at least ten samples old]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 3 | Source rule groups 4/4, 232/345. Destination 3/3, 384/648. |
| Forward log loss | insufficient | — | 3 | Source rule groups 4/4, 232/345. Destination 3/3, 384/648. |
| Reverse Brier loss | insufficient | — | 3 | Source rule groups 3/3, 384/648. Destination 4/4, 232/345. |
| Reverse log loss | insufficient | — | 3 | Source rule groups 3/3, 384/648. Destination 4/4, 232/345. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 20935

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: at least one of [at least one water contact] and [a motor angle of at least 25°]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 7.85512736256599e-06 | 105 | Ordinary 0.08270874318, sphere 0.08270088806. Source rule groups 0/105, 12/244. Destination 0/238, 58/413. |
| Forward log loss | pass | 0.000839817114709818 | 105 | Ordinary 0.3112237249, sphere 0.3103839077. Source rule groups 0/105, 12/244. Destination 0/238, 58/413. |
| Reverse Brier loss | pass | 0.000474376673695091 | 105 | Ordinary 0.03640335426, sphere 0.03592897759. Source rule groups 0/238, 58/413. Destination 0/105, 12/244. |
| Reverse log loss | pass | 0.00545320635420382 | 105 | Ordinary 0.1699500005, sphere 0.1644967942. Source rule groups 0/238, 58/413. Destination 0/105, 12/244. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20940

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: at least one of [at least one water contact] and [a motor angle of at least 25°]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.09693631643037e-05 | 105 | Ordinary 0.2475437595, sphere 0.2475547289. Source rule groups 75/105, 161/244. Destination 148/238, 239/413. |
| Forward log loss | fail | -2.55336618933955e-05 | 105 | Ordinary 0.6894464315, sphere 0.6894719652. Source rule groups 75/105, 161/244. Destination 148/238, 239/413. |
| Reverse Brier loss | pass | 3.78917153165403e-06 | 105 | Ordinary 0.2255020868, sphere 0.2254982976. Source rule groups 148/238, 239/413. Destination 75/105, 161/244. |
| Reverse log loss | pass | 7.9069311788027e-06 | 105 | Ordinary 0.6436432186, sphere 0.6436353116. Source rule groups 148/238, 239/413. Destination 75/105, 161/244. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20945

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000960357841045534 | 71 | Ordinary 0.07581878237, sphere 0.07677914021. Source rule groups 12/71, 0/278. Destination 56/276, 2/375. |
| Forward log loss | fail | -0.00370444679750581 | 71 | Ordinary 0.2545758718, sphere 0.2582803186. Source rule groups 12/71, 0/278. Destination 56/276, 2/375. |
| Reverse Brier loss | pass | 0.000724968317139078 | 71 | Ordinary 0.0305221044, sphere 0.02979713608. Source rule groups 56/276, 2/375. Destination 12/71, 0/278. |
| Reverse log loss | pass | 0.00931116179961505 | 71 | Ordinary 0.132148604, sphere 0.1228374422. Source rule groups 56/276, 2/375. Destination 12/71, 0/278. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20950

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -7.56129287129981e-06 | 71 | Ordinary 0.2464513236, sphere 0.2464588849. Source rule groups 46/71, 190/278. Destination 153/276, 234/375. |
| Forward log loss | fail | -1.68885132229013e-05 | 71 | Ordinary 0.6869467082, sphere 0.6869635967. Source rule groups 46/71, 190/278. Destination 153/276, 234/375. |
| Reverse Brier loss | pass | 7.6840378158971e-06 | 71 | Ordinary 0.2242616412, sphere 0.2242539571. Source rule groups 153/276, 234/375. Destination 46/71, 190/278. |
| Reverse log loss | pass | 1.6034683281041e-05 | 71 | Ordinary 0.6410544849, sphere 0.6410384502. Source rule groups 153/276, 234/375. Destination 46/71, 190/278. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20955

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 4 | Source rule groups 0/4, 12/345. Destination 0/13, 58/638. |
| Forward log loss | insufficient | — | 4 | Source rule groups 0/4, 12/345. Destination 0/13, 58/638. |
| Reverse Brier loss | insufficient | — | 4 | Source rule groups 0/13, 58/638. Destination 0/4, 12/345. |
| Reverse log loss | insufficient | — | 4 | Source rule groups 0/13, 58/638. Destination 0/4, 12/345. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 20960

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 4 | Source rule groups 4/4, 232/345. Destination 10/13, 377/638. |
| Forward log loss | insufficient | — | 4 | Source rule groups 4/4, 232/345. Destination 10/13, 377/638. |
| Reverse Brier loss | insufficient | — | 4 | Source rule groups 10/13, 377/638. Destination 4/4, 232/345. |
| Reverse log loss | insufficient | — | 4 | Source rule groups 10/13, 377/638. Destination 4/4, 232/345. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 20965

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: exactly one of [at least one water contact] and [a contact state at least ten samples old]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.4907319092749e-05 | 88 | Ordinary 0.08267557673, sphere 0.08272048405. Source rule groups 0/136, 12/213. Destination 0/88, 58/563. |
| Forward log loss | fail | -0.000162201612576129 | 88 | Ordinary 0.3123767849, sphere 0.3125389865. Source rule groups 0/136, 12/213. Destination 0/88, 58/563. |
| Reverse Brier loss | pass | 0.000399330477922656 | 88 | Ordinary 0.03432782026, sphere 0.03392848978. Source rule groups 0/88, 58/563. Destination 0/136, 12/213. |
| Reverse log loss | pass | 0.00497024336221996 | 88 | Ordinary 0.1579390204, sphere 0.1529687771. Source rule groups 0/88, 58/563. Destination 0/136, 12/213. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20970

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: exactly one of [at least one water contact] and [a contact state at least ten samples old]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -6.49763364651834e-06 | 88 | Ordinary 0.2467005548, sphere 0.2467070525. Source rule groups 96/136, 140/213. Destination 53/88, 334/563. |
| Forward log loss | fail | -1.4802768866895e-05 | 88 | Ordinary 0.6875073442, sphere 0.687522147. Source rule groups 96/136, 140/213. Destination 53/88, 334/563. |
| Reverse Brier loss | pass | 2.03728314246421e-07 | 88 | Ordinary 0.2254105368, sphere 0.225410333. Source rule groups 53/88, 334/563. Destination 96/136, 140/213. |
| Reverse log loss | pass | 4.23601720478395e-07 | 88 | Ordinary 0.643467819, sphere 0.6434673954. Source rule groups 53/88, 334/563. Destination 96/136, 140/213. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20975

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: exactly one of [at least one water contact] and [a motor angle of at least 25°]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward log loss, Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.04900480588088e-06 | 23 | Ordinary 0.08373390443, sphere 0.08373495343. Source rule groups 12/309, 0/40. Destination 58/628, 0/23. |
| Forward log loss | pass | 6.37149454485453e-06 | 23 | Ordinary 0.3261022114, sphere 0.3260958399. Source rule groups 12/309, 0/40. Destination 58/628, 0/23. |
| Reverse Brier loss | pass | 6.92078011057459e-05 | 23 | Ordinary 0.03584196259, sphere 0.03577275479. Source rule groups 58/628, 0/23. Destination 12/309, 0/40. |
| Reverse log loss | pass | 0.000694098726610498 | 23 | Ordinary 0.1703303785, sphere 0.1696362798. Source rule groups 58/628, 0/23. Destination 12/309, 0/40. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 13 and UAD sphere coordinates (0.197530864197531, 0.790123456790123, -0.580246913580247).

## Phase 20980

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: exactly one of [at least one water contact] and [a motor angle of at least 25°]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Reverse Brier loss, Reverse log loss. Failed — Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.92671994972515e-09 | 23 | Ordinary 0.2479789062, sphere 0.2479789032. Source rule groups 210/309, 26/40. Destination 371/628, 16/23. |
| Forward log loss | fail | -3.9869400003667e-09 | 23 | Ordinary 0.6903940223, sphere 0.6903940263. Source rule groups 210/309, 26/40. Destination 371/628, 16/23. |
| Reverse Brier loss | pass | 1.4451106009894e-06 | 23 | Ordinary 0.2255907169, sphere 0.2255892718. Source rule groups 371/628, 16/23. Destination 210/309, 26/40. |
| Reverse log loss | pass | 3.13045249622501e-06 | 23 | Ordinary 0.6438302888, sphere 0.6438271583. Source rule groups 371/628, 16/23. Destination 210/309, 26/40. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 31 and UAD sphere coordinates (0.539325842696629, 0.719101123595506, -0.438202247191011).

## Phase 20985

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.51189441424038e-05 | 92 | Ordinary 0.0831811347, sphere 0.08321625364. Source rule groups 12/244, 0/105. Destination 56/559, 2/92. |
| Forward log loss | fail | -0.000478188634445265 | 92 | Ordinary 0.319005034, sphere 0.3194832226. Source rule groups 12/244, 0/105. Destination 56/559, 2/92. |
| Reverse Brier loss | pass | 0.000151099400141574 | 92 | Ordinary 0.03520325749, sphere 0.03505215809. Source rule groups 56/559, 2/92. Destination 12/244, 0/105. |
| Reverse log loss | pass | 0.00140871133801559 | 92 | Ordinary 0.1654800793, sphere 0.164071368. Source rule groups 56/559, 2/92. Destination 12/244, 0/105. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20990

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.0075338499358e-06 | 92 | Ordinary 0.2468554977, sphere 0.2468585052. Source rule groups 162/244, 74/105. Destination 327/559, 60/92. |
| Forward log loss | fail | -6.86006328931565e-06 | 92 | Ordinary 0.6878441531, sphere 0.6878510132. Source rule groups 162/244, 74/105. Destination 327/559, 60/92. |
| Reverse Brier loss | pass | 1.06435290601892e-05 | 92 | Ordinary 0.2245019542, sphere 0.2244913106. Source rule groups 327/559, 60/92. Destination 162/244, 74/105. |
| Reverse log loss | pass | 2.26205092979104e-05 | 92 | Ordinary 0.6415431804, sphere 0.6415205599. Source rule groups 327/559, 60/92. Destination 162/244, 74/105. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20995

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -6.12808135079662e-05 | 107 | Ordinary 0.08242115782, sphere 0.08248243863. Source rule groups 0/150, 12/199. Destination 0/107, 58/544. |
| Forward log loss | fail | -0.000213078332096939 | 107 | Ordinary 0.3093364661, sphere 0.3095495444. Source rule groups 0/150, 12/199. Destination 0/107, 58/544. |
| Reverse Brier loss | pass | 0.000459921953497165 | 107 | Ordinary 0.03410050705, sphere 0.03364058509. Source rule groups 0/107, 58/544. Destination 0/150, 12/199. |
| Reverse log loss | pass | 0.00583302561149232 | 107 | Ordinary 0.1560314919, sphere 0.1501984663. Source rule groups 0/107, 58/544. Destination 0/150, 12/199. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21000

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.63187158619404e-07 | 107 | Ordinary 0.2474688152, sphere 0.2474689784. Source rule groups 102/150, 134/199. Destination 67/107, 320/544. |
| Forward log loss | fail | -3.71597158377313e-07 | 107 | Ordinary 0.6892307973, sphere 0.6892311689. Source rule groups 102/150, 134/199. Destination 67/107, 320/544. |
| Reverse Brier loss | pass | 3.45115539387986e-06 | 107 | Ordinary 0.2249125996, sphere 0.2249091485. Source rule groups 67/107, 320/544. Destination 102/150, 134/199. |
| Reverse log loss | pass | 7.24571773980109e-06 | 107 | Ordinary 0.6424221561, sphere 0.6424149103. Source rule groups 67/107, 320/544. Destination 102/150, 134/199. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21005

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward log loss, Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.9666896547435e-05 | 78 | Ordinary 0.08303810499, sphere 0.08305777188. Source rule groups 0/108, 12/241. Destination 0/78, 58/573. |
| Forward log loss | pass | 1.39276884787987e-05 | 78 | Ordinary 0.3167072654, sphere 0.3166933377. Source rule groups 0/108, 12/241. Destination 0/78, 58/573. |
| Reverse Brier loss | pass | 0.00030960423926997 | 78 | Ordinary 0.03484861101, sphere 0.03453900677. Source rule groups 0/78, 58/573. Destination 0/108, 12/241. |
| Reverse log loss | pass | 0.00379311010041652 | 78 | Ordinary 0.161963963, sphere 0.1581708529. Source rule groups 0/78, 58/573. Destination 0/108, 12/241. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 13 and UAD sphere coordinates (0.197530864197531, 0.790123456790123, -0.580246913580247).

## Phase 21010

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.99988123336759e-06 | 78 | Ordinary 0.2468764536, sphere 0.2468794535. Source rule groups 76/108, 160/241. Destination 50/78, 337/573. |
| Forward log loss | fail | -6.84139523987604e-06 | 78 | Ordinary 0.6878920578, sphere 0.6878988992. Source rule groups 76/108, 160/241. Destination 50/78, 337/573. |
| Reverse Brier loss | pass | 6.90027284111494e-06 | 78 | Ordinary 0.2246013338, sphere 0.2245944336. Source rule groups 50/78, 337/573. Destination 76/108, 160/241. |
| Reverse log loss | pass | 1.4588823853745e-05 | 78 | Ordinary 0.6417636271, sphere 0.6417490383. Source rule groups 50/78, 337/573. Destination 76/108, 160/241. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21015

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: [at least one water contact] with [a contact state at least ten samples old] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.00072491725158437 | 85 | Ordinary 0.07701396319, sphere 0.07773888044. Source rule groups 0/264, 12/85. Destination 0/344, 58/307. |
| Forward log loss | fail | -0.00236353767338077 | 85 | Ordinary 0.2603334801, sphere 0.2626970178. Source rule groups 0/264, 12/85. Destination 0/344, 58/307. |
| Reverse Brier loss | pass | 0.000929292901419469 | 85 | Ordinary 0.03110219212, sphere 0.03017289922. Source rule groups 0/344, 58/307. Destination 0/264, 12/85. |
| Reverse log loss | pass | 0.0130024187289802 | 85 | Ordinary 0.1344452338, sphere 0.1214428151. Source rule groups 0/344, 58/307. Destination 0/264, 12/85. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21020

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: [at least one water contact] with [a contact state at least ten samples old] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.03175668411215e-05 | 85 | Ordinary 0.2457972937, sphere 0.2458176112. Source rule groups 183/264, 53/85. Destination 213/344, 174/307. |
| Forward log loss | fail | -4.4839590741752e-05 | 85 | Ordinary 0.6855292102, sphere 0.6855740498. Source rule groups 183/264, 53/85. Destination 213/344, 174/307. |
| Reverse Brier loss | pass | 5.06562059640614e-06 | 85 | Ordinary 0.22417854, sphere 0.2241734744. Source rule groups 213/344, 174/307. Destination 183/264, 53/85. |
| Reverse log loss | pass | 1.05855573840907e-05 | 85 | Ordinary 0.6408934119, sphere 0.6408828264. Source rule groups 213/344, 174/307. Destination 183/264, 53/85. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21025

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: [at least one water contact] with [a motor angle of at least 25°] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 2 | Source rule groups 12/336, 0/13. Destination 58/649, 0/2. |
| Forward log loss | insufficient | — | 2 | Source rule groups 12/336, 0/13. Destination 58/649, 0/2. |
| Reverse Brier loss | insufficient | — | 2 | Source rule groups 58/649, 0/2. Destination 12/336, 0/13. |
| Reverse log loss | insufficient | — | 2 | Source rule groups 58/649, 0/2. Destination 12/336, 0/13. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 21030

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: [at least one water contact] with [a motor angle of at least 25°] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 2 | Source rule groups 226/336, 10/13. Destination 386/649, 1/2. |
| Forward log loss | insufficient | — | 2 | Source rule groups 226/336, 10/13. Destination 386/649, 1/2. |
| Reverse Brier loss | insufficient | — | 2 | Source rule groups 386/649, 1/2. Destination 226/336, 10/13. |
| Reverse log loss | insufficient | — | 2 | Source rule groups 386/649, 1/2. Destination 226/336, 10/13. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 21035

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: [two or more protein contacts] with [a contact state at least ten samples old] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.13512909355462e-06 | 18 | Ordinary 0.08391773897, sphere 0.0839188741. Source rule groups 12/331, 0/18. Destination 56/617, 2/34. |
| Forward log loss | fail | -1.73415568160418e-05 | 18 | Ordinary 0.3287651929, sphere 0.3287825345. Source rule groups 12/331, 0/18. Destination 56/617, 2/34. |
| Reverse Brier loss | pass | 2.15792037003976e-06 | 18 | Ordinary 0.03627076016, sphere 0.03626860224. Source rule groups 56/617, 2/34. Destination 12/331, 0/18. |
| Reverse log loss | pass | 1.44563995176095e-05 | 18 | Ordinary 0.1736893291, sphere 0.1736748727. Source rule groups 56/617, 2/34. Destination 12/331, 0/18. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21040

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: [two or more protein contacts] with [a contact state at least ten samples old] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.37934979960275e-06 | 18 | Ordinary 0.2481448354, sphere 0.2481424561. Source rule groups 225/331, 11/18. Destination 363/617, 24/34. |
| Forward log loss | pass | 5.14331097567489e-06 | 18 | Ordinary 0.6907621268, sphere 0.6907569835. Source rule groups 225/331, 11/18. Destination 363/617, 24/34. |
| Reverse Brier loss | fail | -3.12465452559363e-06 | 18 | Ordinary 0.2262124301, sphere 0.2262155548. Source rule groups 363/617, 24/34. Destination 225/331, 11/18. |
| Reverse log loss | fail | -6.88248324232088e-06 | 18 | Ordinary 0.6451359097, sphere 0.6451427922. Source rule groups 363/617, 24/34. Destination 225/331, 11/18. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21045

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward log loss, Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -7.59707879105509e-08 | 114 | Ordinary 0.08258921355, sphere 0.08258928952. Source rule groups 12/235, 0/114. Destination 58/414, 0/237. |
| Forward log loss | pass | 0.000795668265573812 | 114 | Ordinary 0.3097717588, sphere 0.3089760906. Source rule groups 12/235, 0/114. Destination 58/414, 0/237. |
| Reverse Brier loss | pass | 0.000495777713185347 | 114 | Ordinary 0.03609897612, sphere 0.0356031984. Source rule groups 58/414, 0/237. Destination 12/235, 0/114. |
| Reverse log loss | pass | 0.00582348317372444 | 114 | Ordinary 0.1679257102, sphere 0.162102227. Source rule groups 58/414, 0/237. Destination 12/235, 0/114. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 13 and UAD sphere coordinates (0.197530864197531, 0.790123456790123, -0.580246913580247).

## Phase 21050

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -9.70377125786293e-06 | 114 | Ordinary 0.2475357428, sphere 0.2475454465. Source rule groups 155/235, 81/114. Destination 241/414, 146/237. |
| Forward log loss | fail | -2.25013962449339e-05 | 114 | Ordinary 0.68942381, sphere 0.6894463114. Source rule groups 155/235, 81/114. Destination 241/414, 146/237. |
| Reverse Brier loss | pass | 2.37801951449845e-06 | 114 | Ordinary 0.2254555543, sphere 0.2254531763. Source rule groups 241/414, 146/237. Destination 155/235, 81/114. |
| Reverse log loss | pass | 4.95636638475627e-06 | 114 | Ordinary 0.6435523774, sphere 0.643547421. Source rule groups 241/414, 146/237. Destination 155/235, 81/114. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21055

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward log loss, Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.73462103886369e-05 | 156 | Ordinary 0.08177592564, sphere 0.08183327185. Source rule groups 12/193, 0/156. Destination 58/375, 0/276. |
| Forward log loss | pass | 0.000584500243798081 | 156 | Ordinary 0.300111542, sphere 0.2995270417. Source rule groups 12/193, 0/156. Destination 58/375, 0/276. |
| Reverse Brier loss | pass | 0.000668357845399092 | 156 | Ordinary 0.03520496673, sphere 0.03453660888. Source rule groups 58/375, 0/276. Destination 12/193, 0/156. |
| Reverse log loss | pass | 0.00803663036457108 | 156 | Ordinary 0.160954269, sphere 0.1529176386. Source rule groups 58/375, 0/276. Destination 12/193, 0/156. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 13 and UAD sphere coordinates (0.197530864197531, 0.790123456790123, -0.580246913580247).

## Phase 21060

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.15564124059109e-06 | 156 | Ordinary 0.247464562, sphere 0.2474657177. Source rule groups 129/193, 107/156. Destination 217/375, 170/276. |
| Forward log loss | fail | -2.63436899017311e-06 | 156 | Ordinary 0.6892256314, sphere 0.6892282658. Source rule groups 129/193, 107/156. Destination 217/375, 170/276. |
| Reverse Brier loss | pass | 2.80245771439036e-06 | 156 | Ordinary 0.2255209856, sphere 0.2255181831. Source rule groups 217/375, 170/276. Destination 129/193, 107/156. |
| Reverse log loss | pass | 5.83205273807508e-06 | 156 | Ordinary 0.6436861814, sphere 0.6436803493. Source rule groups 217/375, 170/276. Destination 129/193, 107/156. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21065

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: [a contact state at least ten samples old] with [at least one water contact] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward log loss, Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.28066118882247e-05 | 128 | Ordinary 0.08233381369, sphere 0.0823466203. Source rule groups 12/221, 0/128. Destination 58/395, 0/256. |
| Forward log loss | pass | 0.000800522621084432 | 128 | Ordinary 0.3065553217, sphere 0.3057547991. Source rule groups 12/221, 0/128. Destination 58/395, 0/256. |
| Reverse Brier loss | pass | 0.000565511988679102 | 128 | Ordinary 0.03591591852, sphere 0.03535040653. Source rule groups 58/395, 0/256. Destination 12/221, 0/128. |
| Reverse log loss | pass | 0.00663008752100958 | 128 | Ordinary 0.1661649285, sphere 0.159534841. Source rule groups 58/395, 0/256. Destination 12/221, 0/128. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 13 and UAD sphere coordinates (0.197530864197531, 0.790123456790123, -0.580246913580247).

## Phase 21070

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: [a contact state at least ten samples old] with [at least one water contact] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -9.07860680798844e-08 | 128 | Ordinary 0.2475885132, sphere 0.247588604. Source rule groups 149/221, 87/128. Destination 227/395, 160/256. |
| Forward log loss | fail | -2.07023595821809e-07 | 128 | Ordinary 0.6895035879, sphere 0.689503795. Source rule groups 149/221, 87/128. Destination 227/395, 160/256. |
| Reverse Brier loss | pass | 4.64352513793176e-06 | 128 | Ordinary 0.2258574925, sphere 0.225852849. Source rule groups 227/395, 160/256. Destination 149/221, 87/128. |
| Reverse log loss | pass | 9.67286870479089e-06 | 128 | Ordinary 0.6443763303, sphere 0.6443666574. Source rule groups 227/395, 160/256. Destination 149/221, 87/128. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).
