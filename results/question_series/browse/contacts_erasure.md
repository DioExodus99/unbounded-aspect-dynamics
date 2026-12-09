# Salt-water partner contact · Prediction when a clue goes missing

Every heading opens one four-test series. Score means baseline Brier minus rule Brier.

## Phase 20176

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 2.88574745082593e-05 | 78 | Frequency Brier 0.08416005212, rule Brier 0.08413119464. Evaluation N=248. |
| First clue erased | fail | -5.29790100655264e-05 | 58 | Frequency Brier 0.08416005212, rule Brier 0.08421303113. Evaluation N=248. |
| Second clue erased | pass | 6.8107864839323e-05 | 41 | Frequency Brier 0.08416005212, rule Brier 0.08409194425. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000349001259722634 | 41 | Frequency Brier 0.08416005212, rule Brier 0.08450905338. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 20181

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00603014994732967 | 78 | Frequency Brier 0.1586741195, rule Brier 0.1647042694. Evaluation N=248. |
| First clue erased | fail | -0.0038448379791389 | 58 | Frequency Brier 0.1586741195, rule Brier 0.1625189575. Evaluation N=248. |
| Second clue erased | fail | -0.00140987227695324 | 41 | Frequency Brier 0.1586741195, rule Brier 0.1600839917. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00853270083886656 | 41 | Frequency Brier 0.1586741195, rule Brier 0.1672068203. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20186

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 2.10722332054103e-05 | 27 | Frequency Brier 0.08416005212, rule Brier 0.08413897988. Evaluation N=248. |
| First clue erased | pass | 2.46429198240417e-05 | 27 | Frequency Brier 0.08416005212, rule Brier 0.0841354092. Evaluation N=248. |
| Second clue erased | pass | 1.3773846900586e-05 | 27 | Frequency Brier 0.08416005212, rule Brier 0.08414627827. Evaluation N=248. |
| Worse erasure for each case | fail | -1.25333632212399e-05 | 27 | Frequency Brier 0.08416005212, rule Brier 0.08417258548. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 20191

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00147209516508046 | 27 | Frequency Brier 0.1586741195, rule Brier 0.1601462146. Evaluation N=248. |
| First clue erased | fail | -0.000607538287387716 | 27 | Frequency Brier 0.1586741195, rule Brier 0.1592816578. Evaluation N=248. |
| Second clue erased | pass | 0.000102424440365789 | 27 | Frequency Brier 0.1586741195, rule Brier 0.158571695. Evaluation N=248. |
| Worse erasure for each case | fail | -0.005339447419068 | 27 | Frequency Brier 0.1586741195, rule Brier 0.1640135669. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 20196

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 3.53762940115132e-05 | 59 | Frequency Brier 0.08416005212, rule Brier 0.08412467582. Evaluation N=248. |
| First clue erased | pass | 3.79773592264487e-05 | 25 | Frequency Brier 0.08416005212, rule Brier 0.08412207476. Evaluation N=248. |
| Second clue erased | pass | 3.12078171037788e-05 | 41 | Frequency Brier 0.08416005212, rule Brier 0.0841288443. Evaluation N=248. |
| Worse erasure for each case | fail | -4.9682802284956e-05 | 25 | Frequency Brier 0.08416005212, rule Brier 0.08420973492. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 20201

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000219584756692814 | 59 | Frequency Brier 0.1586741195, rule Brier 0.1584545347. Evaluation N=248. |
| First clue erased | pass | 1.51002155476809e-05 | 25 | Frequency Brier 0.1586741195, rule Brier 0.1586590193. Evaluation N=248. |
| Second clue erased | pass | 0.000237792966983036 | 41 | Frequency Brier 0.1586741195, rule Brier 0.1584363265. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00184171587573345 | 25 | Frequency Brier 0.1586741195, rule Brier 0.1605158353. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 20206

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 7.36003220260378e-05 | 112 | Frequency Brier 0.08416005212, rule Brier 0.0840864518. Evaluation N=248. |
| First clue erased | pass | 0.000320019691424686 | 84 | Frequency Brier 0.08416005212, rule Brier 0.08384003243. Evaluation N=248. |
| Second clue erased | fail | -0.000398938998770582 | 41 | Frequency Brier 0.08416005212, rule Brier 0.08455899112. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00268388851365632 | 41 | Frequency Brier 0.08416005212, rule Brier 0.08684394063. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20211

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -6.9831086266875e-05 | 112 | Frequency Brier 0.1586741195, rule Brier 0.1587439506. Evaluation N=248. |
| First clue erased | fail | -0.000221381653142616 | 84 | Frequency Brier 0.1586741195, rule Brier 0.1588955011. Evaluation N=248. |
| Second clue erased | pass | 0.000147815152779979 | 41 | Frequency Brier 0.1586741195, rule Brier 0.1585263043. Evaluation N=248. |
| Worse erasure for each case | fail | -0.0026611161946786 | 41 | Frequency Brier 0.1586741195, rule Brier 0.1613352357. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 20216

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000457871354109726 | 16 | Frequency Brier 0.08416005212, rule Brier 0.08461792347. Evaluation N=248. |
| First clue erased | fail | -0.000607737935427621 | 16 | Frequency Brier 0.08416005212, rule Brier 0.08476779005. Evaluation N=248. |
| Second clue erased | pass | 5.68872429227707e-05 | 16 | Frequency Brier 0.08416005212, rule Brier 0.08410316487. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00168478817605947 | 16 | Frequency Brier 0.08416005212, rule Brier 0.08584484029. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 20221

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000302051585631763 | 16 | Frequency Brier 0.1586741195, rule Brier 0.1589761711. Evaluation N=248. |
| First clue erased | fail | -0.000214346603704174 | 16 | Frequency Brier 0.1586741195, rule Brier 0.1588884661. Evaluation N=248. |
| Second clue erased | pass | 0.00022298574401014 | 16 | Frequency Brier 0.1586741195, rule Brier 0.1584511337. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00292474765775239 | 16 | Frequency Brier 0.1586741195, rule Brier 0.1615988671. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 20226

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 5.08655847202416e-05 | 78 | Frequency Brier 0.08416005212, rule Brier 0.08410918653. Evaluation N=248. |
| First clue erased | fail | -0.000126232838457974 | 25 | Frequency Brier 0.08416005212, rule Brier 0.08428628496. Evaluation N=248. |
| Second clue erased | pass | 8.81524820334212e-05 | 58 | Frequency Brier 0.08416005212, rule Brier 0.08407189964. Evaluation N=248. |
| Worse erasure for each case | fail | -0.0005657846626754 | 25 | Frequency Brier 0.08416005212, rule Brier 0.08472583678. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 20231

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00422914637073143 | 78 | Frequency Brier 0.1586741195, rule Brier 0.1629032658. Evaluation N=248. |
| First clue erased | fail | -0.00050651150037459 | 25 | Frequency Brier 0.1586741195, rule Brier 0.159180631. Evaluation N=248. |
| Second clue erased | fail | -0.0038448379791389 | 58 | Frequency Brier 0.1586741195, rule Brier 0.1625189575. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00942145527475347 | 25 | Frequency Brier 0.1586741195, rule Brier 0.1680955747. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20236

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000392451509829431 | 104 | Frequency Brier 0.08416005212, rule Brier 0.08376760061. Evaluation N=248. |
| First clue erased | pass | 0.000288446978155069 | 84 | Frequency Brier 0.08416005212, rule Brier 0.08387160514. Evaluation N=248. |
| Second clue erased | pass | 0.000125828707684669 | 58 | Frequency Brier 0.08416005212, rule Brier 0.08403422341. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00156077047000761 | 58 | Frequency Brier 0.08416005212, rule Brier 0.08572082259. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 20241

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000310717136957128 | 104 | Frequency Brier 0.1586741195, rule Brier 0.1589848366. Evaluation N=248. |
| First clue erased | pass | 7.03772865379149e-06 | 84 | Frequency Brier 0.1586741195, rule Brier 0.1586670817. Evaluation N=248. |
| Second clue erased | fail | -0.000318926708580608 | 58 | Frequency Brier 0.1586741195, rule Brier 0.1589930462. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00118503074771598 | 58 | Frequency Brier 0.1586741195, rule Brier 0.1598591502. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 20246

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000588311247790477 | 30 | Frequency Brier 0.08416005212, rule Brier 0.08474836337. Evaluation N=248. |
| First clue erased | fail | -4.66030882456669e-05 | 25 | Frequency Brier 0.08416005212, rule Brier 0.08420665521. Evaluation N=248. |
| Second clue erased | fail | -0.000461004240519078 | 30 | Frequency Brier 0.08416005212, rule Brier 0.08462105636. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00127872862161801 | 25 | Frequency Brier 0.08416005212, rule Brier 0.08543878074. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20251

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -1.16520958025057e-05 | 30 | Frequency Brier 0.1586741195, rule Brier 0.1586857716. Evaluation N=248. |
| First clue erased | fail | -8.39981242709009e-06 | 25 | Frequency Brier 0.1586741195, rule Brier 0.1586825193. Evaluation N=248. |
| Second clue erased | fail | -0.000274957040618695 | 30 | Frequency Brier 0.1586741195, rule Brier 0.1589490765. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00317770619181415 | 25 | Frequency Brier 0.1586741195, rule Brier 0.1618518257. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20256

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00151964747461446 | 20 | Frequency Brier 0.08416005212, rule Brier 0.08567969959. Evaluation N=248. |
| First clue erased | pass | 0.000172629144148326 | 20 | Frequency Brier 0.08416005212, rule Brier 0.08398742297. Evaluation N=248. |
| Second clue erased | fail | -0.00123079543719605 | 20 | Frequency Brier 0.08416005212, rule Brier 0.08539084755. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00292877130415294 | 20 | Frequency Brier 0.08416005212, rule Brier 0.08708882342. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 20261

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -3.10017509321248e-05 | 20 | Frequency Brier 0.1586741195, rule Brier 0.1587051212. Evaluation N=248. |
| First clue erased | fail | -3.39823444207021e-05 | 20 | Frequency Brier 0.1586741195, rule Brier 0.1587081018. Evaluation N=248. |
| Second clue erased | fail | -3.60035967584271e-05 | 20 | Frequency Brier 0.1586741195, rule Brier 0.1587101231. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000276718566767198 | 20 | Frequency Brier 0.1586741195, rule Brier 0.158950838. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20266

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000780283665290746 | 103 | Frequency Brier 0.08416005212, rule Brier 0.08494033578. Evaluation N=248. |
| First clue erased | pass | 0.000211578309990662 | 84 | Frequency Brier 0.08416005212, rule Brier 0.08394847381. Evaluation N=248. |
| Second clue erased | fail | -0.000760892328211304 | 25 | Frequency Brier 0.08416005212, rule Brier 0.08492094445. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00465340378546902 | 25 | Frequency Brier 0.08416005212, rule Brier 0.0888134559. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 20271

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000311953282606248 | 103 | Frequency Brier 0.1586741195, rule Brier 0.1589860728. Evaluation N=248. |
| First clue erased | fail | -0.000270803860608293 | 84 | Frequency Brier 0.1586741195, rule Brier 0.1589449233. Evaluation N=248. |
| Second clue erased | pass | 1.01616756189582e-05 | 25 | Frequency Brier 0.1586741195, rule Brier 0.1586639578. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00325889027313783 | 25 | Frequency Brier 0.1586741195, rule Brier 0.1619330097. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 20276

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -9.21262143895735e-05 | 21 | Frequency Brier 0.08416005212, rule Brier 0.08425217833. Evaluation N=248. |
| First clue erased | fail | -8.8379932122018e-05 | 21 | Frequency Brier 0.08416005212, rule Brier 0.08424843205. Evaluation N=248. |
| Second clue erased | pass | 0.000125099090670683 | 21 | Frequency Brier 0.08416005212, rule Brier 0.08403495303. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000557732374772024 | 21 | Frequency Brier 0.08416005212, rule Brier 0.08471778449. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 20281

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -5.05409731605677e-05 | 21 | Frequency Brier 0.1586741195, rule Brier 0.1587246604. Evaluation N=248. |
| First clue erased | pass | 7.54550609894933e-05 | 21 | Frequency Brier 0.1586741195, rule Brier 0.1585986644. Evaluation N=248. |
| Second clue erased | pass | 1.64046216551417e-05 | 21 | Frequency Brier 0.1586741195, rule Brier 0.1586577149. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000156886434669323 | 21 | Frequency Brier 0.1586741195, rule Brier 0.1588310059. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 20286

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 5.17697018972973e-06 | 38 | Frequency Brier 0.08416005212, rule Brier 0.08415487515. Evaluation N=248. |
| First clue erased | pass | 1.11053844056991e-05 | 30 | Frequency Brier 0.08416005212, rule Brier 0.08414894673. Evaluation N=248. |
| Second clue erased | pass | 7.9113747460946e-06 | 38 | Frequency Brier 0.08416005212, rule Brier 0.08415214074. Evaluation N=248. |
| Worse erasure for each case | fail | -1.14658469312634e-05 | 30 | Frequency Brier 0.08416005212, rule Brier 0.08417151796. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 20291

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000292792110349743 | 38 | Frequency Brier 0.1586741195, rule Brier 0.1589669116. Evaluation N=248. |
| First clue erased | fail | -2.69801469780784e-05 | 30 | Frequency Brier 0.1586741195, rule Brier 0.1587010996. Evaluation N=248. |
| Second clue erased | fail | -0.000166531371677714 | 38 | Frequency Brier 0.1586741195, rule Brier 0.1588406508. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000856804355082869 | 30 | Frequency Brier 0.1586741195, rule Brier 0.1595309238. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20296

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000391780755564328 | 7 | Frequency Brier 0.08416005212, rule Brier 0.08455183287. Evaluation N=248. |
| First clue erased | fail | -0.000112466372848286 | 7 | Frequency Brier 0.08416005212, rule Brier 0.08427251849. Evaluation N=248. |
| Second clue erased | fail | -4.07253911738903e-05 | 7 | Frequency Brier 0.08416005212, rule Brier 0.08420077751. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000323598477963233 | 7 | Frequency Brier 0.08416005212, rule Brier 0.0844836506. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20301

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000615629072079904 | 7 | Frequency Brier 0.1586741195, rule Brier 0.1592897485. Evaluation N=248. |
| First clue erased | fail | -0.000212440487850518 | 7 | Frequency Brier 0.1586741195, rule Brier 0.15888656. Evaluation N=248. |
| Second clue erased | fail | -0.000333925707906968 | 7 | Frequency Brier 0.1586741195, rule Brier 0.1590080452. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00193101748527216 | 7 | Frequency Brier 0.1586741195, rule Brier 0.160605137. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20306

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000111295359675231 | 13 | Frequency Brier 0.08416005212, rule Brier 0.08404875676. Evaluation N=248. |
| First clue erased | fail | -3.67255860423549e-05 | 13 | Frequency Brier 0.08416005212, rule Brier 0.0841967777. Evaluation N=248. |
| Second clue erased | pass | 6.67507922696153e-05 | 13 | Frequency Brier 0.08416005212, rule Brier 0.08409330133. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00024534547258373 | 13 | Frequency Brier 0.08416005212, rule Brier 0.08440539759. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 20311

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000304350139907372 | 13 | Frequency Brier 0.1586741195, rule Brier 0.1589784696. Evaluation N=248. |
| First clue erased | pass | 8.952960664943e-06 | 13 | Frequency Brier 0.1586741195, rule Brier 0.1586651665. Evaluation N=248. |
| Second clue erased | fail | -0.000250554905965011 | 13 | Frequency Brier 0.1586741195, rule Brier 0.1589246744. Evaluation N=248. |
| Worse erasure for each case | fail | -0.0013216465473484 | 13 | Frequency Brier 0.1586741195, rule Brier 0.159995766. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 20316

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 1.25283326311565e-05 | 44 | Frequency Brier 0.08416005212, rule Brier 0.08414752378. Evaluation N=248. |
| First clue erased | pass | 4.96103610997528e-05 | 30 | Frequency Brier 0.08416005212, rule Brier 0.08411044176. Evaluation N=248. |
| Second clue erased | fail | -8.65878951902543e-05 | 44 | Frequency Brier 0.08416005212, rule Brier 0.08424664001. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000605278097113429 | 30 | Frequency Brier 0.08416005212, rule Brier 0.08476533021. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20321

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00651877953735841 | 44 | Frequency Brier 0.1586741195, rule Brier 0.165192899. Evaluation N=248. |
| First clue erased | fail | -6.40247640770475e-05 | 30 | Frequency Brier 0.1586741195, rule Brier 0.1587381442. Evaluation N=248. |
| Second clue erased | fail | -0.0051853051798959 | 44 | Frequency Brier 0.1586741195, rule Brier 0.1638594247. Evaluation N=248. |
| Worse erasure for each case | fail | -0.0131652066646265 | 30 | Frequency Brier 0.1586741195, rule Brier 0.1718393261. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20326

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -6.99374104726619e-05 | 5 | Frequency Brier 0.08416005212, rule Brier 0.08422998953. Evaluation N=248. |
| First clue erased | fail | -8.55231316412852e-06 | 5 | Frequency Brier 0.08416005212, rule Brier 0.08416860443. Evaluation N=248. |
| Second clue erased | pass | 1.78697547132123e-05 | 5 | Frequency Brier 0.08416005212, rule Brier 0.08414218236. Evaluation N=248. |
| Worse erasure for each case | fail | -3.47862906365931e-05 | 5 | Frequency Brier 0.08416005212, rule Brier 0.08419483841. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 20331

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00045737139238422 | 5 | Frequency Brier 0.1586741195, rule Brier 0.1591314909. Evaluation N=248. |
| First clue erased | fail | -6.41925826441458e-05 | 5 | Frequency Brier 0.1586741195, rule Brier 0.1587383121. Evaluation N=248. |
| Second clue erased | fail | -0.000191740790721734 | 5 | Frequency Brier 0.1586741195, rule Brier 0.1588658603. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000534024938281308 | 5 | Frequency Brier 0.1586741195, rule Brier 0.1592081444. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20336

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000115279214739958 | 15 | Frequency Brier 0.08416005212, rule Brier 0.0840447729. Evaluation N=248. |
| First clue erased | pass | 0.000173501314778876 | 15 | Frequency Brier 0.08416005212, rule Brier 0.0839865508. Evaluation N=248. |
| Second clue erased | pass | 0.000114590604193679 | 15 | Frequency Brier 0.08416005212, rule Brier 0.08404546151. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000734923851058306 | 15 | Frequency Brier 0.08416005212, rule Brier 0.08489497597. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 20341

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.0061832806938158 | 15 | Frequency Brier 0.1586741195, rule Brier 0.1648574002. Evaluation N=248. |
| First clue erased | fail | -7.54680637054805e-05 | 15 | Frequency Brier 0.1586741195, rule Brier 0.1587495875. Evaluation N=248. |
| Second clue erased | fail | -0.00306082268711089 | 15 | Frequency Brier 0.1586741195, rule Brier 0.1617349422. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00767131984047847 | 15 | Frequency Brier 0.1586741195, rule Brier 0.1663454393. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20346

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000441393336836349 | 25 | Frequency Brier 0.08416005212, rule Brier 0.08460144545. Evaluation N=248. |
| First clue erased | fail | -0.000646385461041413 | 25 | Frequency Brier 0.08416005212, rule Brier 0.08480643758. Evaluation N=248. |
| Second clue erased | fail | -5.5096577947833e-05 | 25 | Frequency Brier 0.08416005212, rule Brier 0.0842151487. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00161598951694654 | 25 | Frequency Brier 0.08416005212, rule Brier 0.08577604163. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20351

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -2.63428800731935e-05 | 25 | Frequency Brier 0.1586741195, rule Brier 0.1587004624. Evaluation N=248. |
| First clue erased | fail | -3.58207855707671e-05 | 25 | Frequency Brier 0.1586741195, rule Brier 0.1587099403. Evaluation N=248. |
| Second clue erased | fail | -2.97950719115314e-05 | 25 | Frequency Brier 0.1586741195, rule Brier 0.1587039145. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000111252477469542 | 25 | Frequency Brier 0.1586741195, rule Brier 0.1587853719. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20356

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000182568347117648 | 74 | Frequency Brier 0.08416005212, rule Brier 0.08397748377. Evaluation N=248. |
| First clue erased | pass | 0.000319051666837322 | 74 | Frequency Brier 0.08416005212, rule Brier 0.08384100045. Evaluation N=248. |
| Second clue erased | fail | -0.000259364817717503 | 30 | Frequency Brier 0.08416005212, rule Brier 0.08441941694. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00292012283154662 | 30 | Frequency Brier 0.08416005212, rule Brier 0.08708017495. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20361

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000377667998187253 | 74 | Frequency Brier 0.1586741195, rule Brier 0.1590517875. Evaluation N=248. |
| First clue erased | fail | -0.000293211125578785 | 74 | Frequency Brier 0.1586741195, rule Brier 0.1589673306. Evaluation N=248. |
| Second clue erased | fail | -5.88283518000998e-05 | 30 | Frequency Brier 0.1586741195, rule Brier 0.1587329478. Evaluation N=248. |
| Worse erasure for each case | fail | -0.003465678612455 | 30 | Frequency Brier 0.1586741195, rule Brier 0.1621397981. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20366

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -5.22019042714095e-05 | 6 | Frequency Brier 0.08416005212, rule Brier 0.08421225402. Evaluation N=248. |
| First clue erased | pass | 3.53882750629975e-05 | 6 | Frequency Brier 0.08416005212, rule Brier 0.08412466384. Evaluation N=248. |
| Second clue erased | fail | -5.83496334476408e-05 | 6 | Frequency Brier 0.08416005212, rule Brier 0.08421840175. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000165551136863964 | 6 | Frequency Brier 0.08416005212, rule Brier 0.08432560325. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 20371

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.001119616450931 | 6 | Frequency Brier 0.1586741195, rule Brier 0.1597937359. Evaluation N=248. |
| First clue erased | pass | 3.24718992543716e-05 | 6 | Frequency Brier 0.1586741195, rule Brier 0.1586416476. Evaluation N=248. |
| Second clue erased | fail | -0.000272195879740228 | 6 | Frequency Brier 0.1586741195, rule Brier 0.1589463154. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00227312540233726 | 6 | Frequency Brier 0.1586741195, rule Brier 0.1609472449. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 20376

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 4.49844821323875e-05 | 57 | Frequency Brier 0.08416005212, rule Brier 0.08411506764. Evaluation N=248. |
| First clue erased | fail | -1.9081281642172e-05 | 57 | Frequency Brier 0.08416005212, rule Brier 0.0841791334. Evaluation N=248. |
| Second clue erased | pass | 3.07504697492772e-05 | 41 | Frequency Brier 0.08416005212, rule Brier 0.08412930165. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000178631359968359 | 41 | Frequency Brier 0.08416005212, rule Brier 0.08433868348. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 20381

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00857308943532539 | 57 | Frequency Brier 0.1586741195, rule Brier 0.1672472089. Evaluation N=248. |
| First clue erased | fail | -0.00288949080615605 | 57 | Frequency Brier 0.1586741195, rule Brier 0.1615636103. Evaluation N=248. |
| Second clue erased | fail | -0.000570905590061677 | 41 | Frequency Brier 0.1586741195, rule Brier 0.1592450251. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00677362692825781 | 41 | Frequency Brier 0.1586741195, rule Brier 0.1654477464. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20386

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -6.48555058078287e-05 | 65 | Frequency Brier 0.08416005212, rule Brier 0.08422490762. Evaluation N=248. |
| First clue erased | pass | 0.000102857595561057 | 30 | Frequency Brier 0.08416005212, rule Brier 0.08405719452. Evaluation N=248. |
| Second clue erased | fail | -7.18490779964415e-05 | 41 | Frequency Brier 0.08416005212, rule Brier 0.0842319012. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000369209468604553 | 30 | Frequency Brier 0.08416005212, rule Brier 0.08452926159. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 20391

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00169703361509732 | 65 | Frequency Brier 0.1586741195, rule Brier 0.1603711531. Evaluation N=248. |
| First clue erased | fail | -0.000152782256082423 | 30 | Frequency Brier 0.1586741195, rule Brier 0.1588269017. Evaluation N=248. |
| Second clue erased | fail | -0.000527979816908331 | 41 | Frequency Brier 0.1586741195, rule Brier 0.1592020993. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00271197878817545 | 30 | Frequency Brier 0.1586741195, rule Brier 0.1613860983. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20396

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -8.34288337860922e-05 | 52 | Frequency Brier 0.08416005212, rule Brier 0.08424348095. Evaluation N=248. |
| First clue erased | pass | 0.000150797696331431 | 25 | Frequency Brier 0.08416005212, rule Brier 0.08400925442. Evaluation N=248. |
| Second clue erased | pass | 0.0001232074133488 | 41 | Frequency Brier 0.08416005212, rule Brier 0.0840368447. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000463582242485272 | 25 | Frequency Brier 0.08416005212, rule Brier 0.08462363436. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 20401

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 9.53154020621183e-05 | 52 | Frequency Brier 0.1586741195, rule Brier 0.1585788041. Evaluation N=248. |
| First clue erased | pass | 1.44579899127029e-05 | 25 | Frequency Brier 0.1586741195, rule Brier 0.1586596615. Evaluation N=248. |
| Second clue erased | pass | 0.000290145825039001 | 41 | Frequency Brier 0.1586741195, rule Brier 0.1583839736. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00240599998896115 | 25 | Frequency Brier 0.1586741195, rule Brier 0.1610801195. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 20406

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000388950857673181 | 99 | Frequency Brier 0.08416005212, rule Brier 0.08377110126. Evaluation N=248. |
| First clue erased | pass | 0.000305896666142308 | 84 | Frequency Brier 0.08416005212, rule Brier 0.08385415545. Evaluation N=248. |
| Second clue erased | fail | -0.0001531452857267 | 41 | Frequency Brier 0.08416005212, rule Brier 0.0843131974. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00200510584854917 | 41 | Frequency Brier 0.08416005212, rule Brier 0.08616515797. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20411

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000228532970505568 | 99 | Frequency Brier 0.1586741195, rule Brier 0.1589026524. Evaluation N=248. |
| First clue erased | fail | -0.00022127481804457 | 84 | Frequency Brier 0.1586741195, rule Brier 0.1588953943. Evaluation N=248. |
| Second clue erased | pass | 8.38673992798467e-05 | 41 | Frequency Brier 0.1586741195, rule Brier 0.1585902521. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00269027606088806 | 41 | Frequency Brier 0.1586741195, rule Brier 0.1613643955. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 20416

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000121998798682202 | 60 | Frequency Brier 0.08416005212, rule Brier 0.08428205092. Evaluation N=248. |
| First clue erased | fail | -9.51013187843186e-05 | 30 | Frequency Brier 0.08416005212, rule Brier 0.08425515344. Evaluation N=248. |
| Second clue erased | fail | -0.000159925661013471 | 58 | Frequency Brier 0.08416005212, rule Brier 0.08431997778. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000884255807807321 | 30 | Frequency Brier 0.08416005212, rule Brier 0.08504430793. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20421

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00661174334989023 | 60 | Frequency Brier 0.1586741195, rule Brier 0.1652858628. Evaluation N=248. |
| First clue erased | fail | -0.00022842820446381 | 30 | Frequency Brier 0.1586741195, rule Brier 0.1589025477. Evaluation N=248. |
| Second clue erased | fail | -0.00407235292098437 | 58 | Frequency Brier 0.1586741195, rule Brier 0.1627464724. Evaluation N=248. |
| Worse erasure for each case | fail | -0.0086796058979296 | 30 | Frequency Brier 0.1586741195, rule Brier 0.1673537254. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20426

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 6.8448855817374e-05 | 73 | Frequency Brier 0.08416005212, rule Brier 0.08409160326. Evaluation N=248. |
| First clue erased | fail | -1.51823293182557e-05 | 25 | Frequency Brier 0.08416005212, rule Brier 0.08417523445. Evaluation N=248. |
| Second clue erased | pass | 3.53346000905447e-05 | 58 | Frequency Brier 0.08416005212, rule Brier 0.08412471752. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000133330370234636 | 25 | Frequency Brier 0.08416005212, rule Brier 0.08429338249. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 20431

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00367261191800292 | 73 | Frequency Brier 0.1586741195, rule Brier 0.1623467314. Evaluation N=248. |
| First clue erased | fail | -0.000347495626455946 | 25 | Frequency Brier 0.1586741195, rule Brier 0.1590216151. Evaluation N=248. |
| Second clue erased | fail | -0.00359798367178277 | 58 | Frequency Brier 0.1586741195, rule Brier 0.1622721031. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00884706657049411 | 25 | Frequency Brier 0.1586741195, rule Brier 0.167521186. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20436

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000138162062247441 | 112 | Frequency Brier 0.08416005212, rule Brier 0.08402189006. Evaluation N=248. |
| First clue erased | pass | 0.000107741754013665 | 84 | Frequency Brier 0.08416005212, rule Brier 0.08405231036. Evaluation N=248. |
| Second clue erased | pass | 4.59316972427071e-05 | 58 | Frequency Brier 0.08416005212, rule Brier 0.08411412042. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000372514289972897 | 58 | Frequency Brier 0.08416005212, rule Brier 0.08453256641. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 20441

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 1.56078989399511e-05 | 112 | Frequency Brier 0.1586741195, rule Brier 0.1586585116. Evaluation N=248. |
| First clue erased | fail | -0.000268019730056246 | 84 | Frequency Brier 0.1586741195, rule Brier 0.1589421392. Evaluation N=248. |
| Second clue erased | pass | 0.000559388513224651 | 58 | Frequency Brier 0.1586741195, rule Brier 0.158114731. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00283572601593116 | 58 | Frequency Brier 0.1586741195, rule Brier 0.1615098455. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 20446

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000108184432351013 | 55 | Frequency Brier 0.08416005212, rule Brier 0.08405186768. Evaluation N=248. |
| First clue erased | fail | -0.000162270458083702 | 25 | Frequency Brier 0.08416005212, rule Brier 0.08432232258. Evaluation N=248. |
| Second clue erased | pass | 0.000156494940491747 | 30 | Frequency Brier 0.08416005212, rule Brier 0.08400355718. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000402547627632421 | 25 | Frequency Brier 0.08416005212, rule Brier 0.08456259974. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 20451

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible. Failed — First clue erased, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 5.37471417409729e-05 | 55 | Frequency Brier 0.1586741195, rule Brier 0.1586203723. Evaluation N=248. |
| First clue erased | fail | -0.000105091972931431 | 25 | Frequency Brier 0.1586741195, rule Brier 0.1587792114. Evaluation N=248. |
| Second clue erased | fail | -8.55751976499286e-05 | 30 | Frequency Brier 0.1586741195, rule Brier 0.1587596947. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00130051065821191 | 25 | Frequency Brier 0.1586741195, rule Brier 0.1599746301. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 27 and UAD sphere coordinates (0.657534246575342, 0, -0.753424657534246).

## Phase 20456

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000371689405495368 | 94 | Frequency Brier 0.08416005212, rule Brier 0.08378836271. Evaluation N=248. |
| First clue erased | pass | 0.000202892003910188 | 84 | Frequency Brier 0.08416005212, rule Brier 0.08395716011. Evaluation N=248. |
| Second clue erased | pass | 8.88874162832676e-05 | 30 | Frequency Brier 0.08416005212, rule Brier 0.0840711647. Evaluation N=248. |
| Worse erasure for each case | fail | -0.000867420973283364 | 30 | Frequency Brier 0.08416005212, rule Brier 0.08502747309. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 20461

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00042687030956548 | 94 | Frequency Brier 0.1586741195, rule Brier 0.1591009898. Evaluation N=248. |
| First clue erased | fail | -0.00025240267125573 | 84 | Frequency Brier 0.1586741195, rule Brier 0.1589265221. Evaluation N=248. |
| Second clue erased | fail | -2.58465266030905e-05 | 30 | Frequency Brier 0.1586741195, rule Brier 0.158699966. Evaluation N=248. |
| Worse erasure for each case | fail | -0.0030645589883907 | 30 | Frequency Brier 0.1586741195, rule Brier 0.1617386785. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20466

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000371002403901935 | 97 | Frequency Brier 0.08416005212, rule Brier 0.08453105452. Evaluation N=248. |
| First clue erased | pass | 0.000296669627886659 | 84 | Frequency Brier 0.08416005212, rule Brier 0.08386338249. Evaluation N=248. |
| Second clue erased | fail | -0.000364922092673456 | 25 | Frequency Brier 0.08416005212, rule Brier 0.08452497421. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00353077551635278 | 25 | Frequency Brier 0.08416005212, rule Brier 0.08769082763. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 20471

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000700130887999473 | 97 | Frequency Brier 0.1586741195, rule Brier 0.1593742504. Evaluation N=248. |
| First clue erased | fail | -0.00043562746259887 | 84 | Frequency Brier 0.1586741195, rule Brier 0.1591097469. Evaluation N=248. |
| Second clue erased | pass | 8.80910269795976e-06 | 25 | Frequency Brier 0.1586741195, rule Brier 0.1586653104. Evaluation N=248. |
| Worse erasure for each case | fail | -0.00467497623872043 | 25 | Frequency Brier 0.1586741195, rule Brier 0.1633490957. Evaluation N=248. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).
