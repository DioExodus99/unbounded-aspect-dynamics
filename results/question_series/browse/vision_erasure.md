# First-person visual reports · Prediction when a clue goes missing

Every heading opens one four-test series. Score means baseline Brier minus rule Brier.

## Phase 21076

First-person visual reports. Outcome: an explicit seen report. Rule: both [a rightward spatial cue] and [the second target orientation code]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000145344841844391 | 1017 | Frequency Brier 0.2500194257, rule Brier 0.2498740808. Evaluation N=3561. |
| First clue erased | pass | 6.99235264065845e-05 | 1017 | Frequency Brier 0.2500194257, rule Brier 0.2499495022. Evaluation N=3561. |
| Second clue erased | fail | -7.23601975684551e-05 | 1017 | Frequency Brier 0.2500194257, rule Brier 0.2500917859. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00814847163814464 | 1017 | Frequency Brier 0.2500194257, rule Brier 0.2581678973. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21081

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [a rightward spatial cue] and [the second target orientation code]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 5.16270834380328e-05 | 1017 | Frequency Brier 0.249482995, rule Brier 0.2494313679. Evaluation N=3561. |
| First clue erased | pass | 1.62119269744854e-06 | 1017 | Frequency Brier 0.249482995, rule Brier 0.2494813738. Evaluation N=3561. |
| Second clue erased | fail | -1.18426238807923e-05 | 1017 | Frequency Brier 0.249482995, rule Brier 0.2494948376. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.000958252717548541 | 1017 | Frequency Brier 0.249482995, rule Brier 0.2504412477. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21086

First-person visual reports. Outcome: an explicit seen report. Rule: both [a rightward spatial cue] and [signed target contrast above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 3.01350313151039e-05 | 996 | Frequency Brier 0.2500194257, rule Brier 0.2499892907. Evaluation N=3561. |
| First clue erased | pass | 5.67842270971231e-05 | 996 | Frequency Brier 0.2500194257, rule Brier 0.2499626415. Evaluation N=3561. |
| Second clue erased | fail | -1.9159471594421e-05 | 996 | Frequency Brier 0.2500194257, rule Brier 0.2500385852. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.000672979217000436 | 996 | Frequency Brier 0.2500194257, rule Brier 0.2506924049. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21091

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [a rightward spatial cue] and [signed target contrast above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000139485755901614 | 996 | Frequency Brier 0.249482995, rule Brier 0.2496224807. Evaluation N=3561. |
| First clue erased | fail | -5.18236945162842e-05 | 996 | Frequency Brier 0.249482995, rule Brier 0.2495348186. Evaluation N=3561. |
| Second clue erased | fail | -3.00836360168366e-05 | 996 | Frequency Brier 0.249482995, rule Brier 0.2495130786. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00177718103198379 | 996 | Frequency Brier 0.249482995, rule Brier 0.251260176. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21096

First-person visual reports. Outcome: an explicit seen report. Rule: both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -2.7463690978502e-05 | 1007 | Frequency Brier 0.2500194257, rule Brier 0.2500468894. Evaluation N=3561. |
| First clue erased | pass | 9.35986677168821e-05 | 1007 | Frequency Brier 0.2500194257, rule Brier 0.249925827. Evaluation N=3561. |
| Second clue erased | fail | -0.0001045961865066 | 1007 | Frequency Brier 0.2500194257, rule Brier 0.2501240219. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00295385754649569 | 1007 | Frequency Brier 0.2500194257, rule Brier 0.2529732832. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21101

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -3.10218393378692e-05 | 1007 | Frequency Brier 0.249482995, rule Brier 0.2495140168. Evaluation N=3561. |
| First clue erased | pass | 8.0059083389733e-05 | 1007 | Frequency Brier 0.249482995, rule Brier 0.2494029359. Evaluation N=3561. |
| Second clue erased | fail | -5.26924813488983e-05 | 1007 | Frequency Brier 0.249482995, rule Brier 0.2495356874. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00262781236164009 | 1007 | Frequency Brier 0.249482995, rule Brier 0.2521108073. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21106

First-person visual reports. Outcome: an explicit seen report. Rule: both [a rightward spatial cue] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000199737301029457 | 1823 | Frequency Brier 0.2500194257, rule Brier 0.250219163. Evaluation N=3561. |
| First clue erased | pass | 3.58424734053786e-06 | 391 | Frequency Brier 0.2500194257, rule Brier 0.2500158414. Evaluation N=3561. |
| Second clue erased | fail | -0.000141421143101061 | 1823 | Frequency Brier 0.2500194257, rule Brier 0.2501608468. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00379775151015688 | 391 | Frequency Brier 0.2500194257, rule Brier 0.2538171772. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21111

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [a rightward spatial cue] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000199084009574552 | 1823 | Frequency Brier 0.249482995, rule Brier 0.249682079. Evaluation N=3561. |
| First clue erased | fail | -2.10342669155483e-05 | 391 | Frequency Brier 0.249482995, rule Brier 0.2495040292. Evaluation N=3561. |
| Second clue erased | fail | -0.000103677804123015 | 1823 | Frequency Brier 0.249482995, rule Brier 0.2495866728. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00415097733744704 | 391 | Frequency Brier 0.249482995, rule Brier 0.2536339723. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21116

First-person visual reports. Outcome: an explicit seen report. Rule: both [the second target orientation code] and [signed target contrast above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000154681902399423 | 1019 | Frequency Brier 0.2500194257, rule Brier 0.2501741076. Evaluation N=3561. |
| First clue erased | fail | -0.000287189338023408 | 1019 | Frequency Brier 0.2500194257, rule Brier 0.250306615. Evaluation N=3561. |
| Second clue erased | pass | 8.88020742198514e-05 | 1019 | Frequency Brier 0.2500194257, rule Brier 0.2499306236. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00320536367245911 | 1019 | Frequency Brier 0.2500194257, rule Brier 0.2532247894. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21121

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [the second target orientation code] and [signed target contrast above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000135766371353208 | 1019 | Frequency Brier 0.249482995, rule Brier 0.2496187613. Evaluation N=3561. |
| First clue erased | fail | -3.33298194072906e-05 | 1019 | Frequency Brier 0.249482995, rule Brier 0.2495163248. Evaluation N=3561. |
| Second clue erased | pass | 2.53741947370267e-07 | 1019 | Frequency Brier 0.249482995, rule Brier 0.2494827412. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00131412553537905 | 1019 | Frequency Brier 0.249482995, rule Brier 0.2507971205. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21126

First-person visual reports. Outcome: an explicit seen report. Rule: both [the second target orientation code] and [a cue-side switch from the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -5.43760671926075e-05 | 1017 | Frequency Brier 0.2500194257, rule Brier 0.2500738018. Evaluation N=3561. |
| First clue erased | fail | -6.21317734709192e-05 | 1017 | Frequency Brier 0.2500194257, rule Brier 0.2500815575. Evaluation N=3561. |
| Second clue erased | pass | 4.62225263040683e-05 | 1017 | Frequency Brier 0.2500194257, rule Brier 0.2499732032. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00132857936837016 | 1017 | Frequency Brier 0.2500194257, rule Brier 0.2513480051. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21131

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [the second target orientation code] and [a cue-side switch from the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000141632843234263 | 1017 | Frequency Brier 0.249482995, rule Brier 0.2493413621. Evaluation N=3561. |
| First clue erased | pass | 5.04825922544305e-05 | 1017 | Frequency Brier 0.249482995, rule Brier 0.2494325124. Evaluation N=3561. |
| Second clue erased | fail | -6.31589061744764e-07 | 1017 | Frequency Brier 0.249482995, rule Brier 0.2494836265. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.0014497143403068 | 1017 | Frequency Brier 0.249482995, rule Brier 0.2509327093. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21136

First-person visual reports. Outcome: an explicit seen report. Rule: both [the second target orientation code] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000109231500885293 | 1814 | Frequency Brier 0.2500194257, rule Brier 0.2499101942. Evaluation N=3561. |
| First clue erased | fail | -4.63853047127372e-05 | 391 | Frequency Brier 0.2500194257, rule Brier 0.250065811. Evaluation N=3561. |
| Second clue erased | pass | 7.87397423142044e-05 | 1814 | Frequency Brier 0.2500194257, rule Brier 0.2499406859. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00768945333220289 | 391 | Frequency Brier 0.2500194257, rule Brier 0.257708879. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21141

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [the second target orientation code] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -2.0060500713126e-05 | 1814 | Frequency Brier 0.249482995, rule Brier 0.2495030555. Evaluation N=3561. |
| First clue erased | fail | -7.42771409606435e-06 | 391 | Frequency Brier 0.249482995, rule Brier 0.2494904227. Evaluation N=3561. |
| Second clue erased | fail | -3.90155159862848e-06 | 1814 | Frequency Brier 0.249482995, rule Brier 0.2494868965. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00186235389090619 | 391 | Frequency Brier 0.249482995, rule Brier 0.2513453488. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21146

First-person visual reports. Outcome: an explicit seen report. Rule: both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000589036613854232 | 1037 | Frequency Brier 0.2500194257, rule Brier 0.2494303891. Evaluation N=3561. |
| First clue erased | pass | 0.000117454249111526 | 1037 | Frequency Brier 0.2500194257, rule Brier 0.2499019714. Evaluation N=3561. |
| Second clue erased | pass | 0.000321934960754944 | 1037 | Frequency Brier 0.2500194257, rule Brier 0.2496974907. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00537939794167108 | 1037 | Frequency Brier 0.2500194257, rule Brier 0.2553988236. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21151

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -2.88093963885239e-05 | 1037 | Frequency Brier 0.249482995, rule Brier 0.2495118043. Evaluation N=3561. |
| First clue erased | pass | 7.52640001545068e-05 | 1037 | Frequency Brier 0.249482995, rule Brier 0.249407731. Evaluation N=3561. |
| Second clue erased | fail | -7.42984197314445e-05 | 1037 | Frequency Brier 0.249482995, rule Brier 0.2495572934. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00244685677644549 | 1037 | Frequency Brier 0.249482995, rule Brier 0.2519298517. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21156

First-person visual reports. Outcome: an explicit seen report. Rule: both [signed target contrast above the calibration median] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000429530688592666 | 1805 | Frequency Brier 0.2500194257, rule Brier 0.249589895. Evaluation N=3561. |
| First clue erased | fail | -5.31933297504006e-06 | 391 | Frequency Brier 0.2500194257, rule Brier 0.250024745. Evaluation N=3561. |
| Second clue erased | pass | 0.000374676975798544 | 1805 | Frequency Brier 0.2500194257, rule Brier 0.2496447487. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00723318998353223 | 391 | Frequency Brier 0.2500194257, rule Brier 0.2572526157. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21161

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [signed target contrast above the calibration median] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -8.44317880067669e-05 | 1805 | Frequency Brier 0.249482995, rule Brier 0.2495674267. Evaluation N=3561. |
| First clue erased | fail | -8.63905803927256e-06 | 391 | Frequency Brier 0.249482995, rule Brier 0.249491634. Evaluation N=3561. |
| Second clue erased | fail | -6.0430796967742e-05 | 1805 | Frequency Brier 0.249482995, rule Brier 0.2495434258. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00210695003821812 | 391 | Frequency Brier 0.249482995, rule Brier 0.251589945. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21166

First-person visual reports. Outcome: an explicit seen report. Rule: both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 7.10239952985969e-05 | 1841 | Frequency Brier 0.2500194257, rule Brier 0.2499484017. Evaluation N=3561. |
| First clue erased | pass | 1.13846980193122e-06 | 391 | Frequency Brier 0.2500194257, rule Brier 0.2500182872. Evaluation N=3561. |
| Second clue erased | pass | 0.000117574134215537 | 1841 | Frequency Brier 0.2500194257, rule Brier 0.2499018516. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00531769479235678 | 391 | Frequency Brier 0.2500194257, rule Brier 0.2553371205. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21171

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 8.07329886134134e-05 | 1841 | Frequency Brier 0.249482995, rule Brier 0.249402262. Evaluation N=3561. |
| First clue erased | fail | -1.94225254854796e-05 | 391 | Frequency Brier 0.249482995, rule Brier 0.2495024175. Evaluation N=3561. |
| Second clue erased | pass | 9.70964839675514e-05 | 1841 | Frequency Brier 0.249482995, rule Brier 0.2493858985. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00379883915204374 | 391 | Frequency Brier 0.249482995, rule Brier 0.2532818341. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21176

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [a rightward spatial cue] and [the second target orientation code]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -3.63131695985119e-06 | 1016 | Frequency Brier 0.2500194257, rule Brier 0.250023057. Evaluation N=3561. |
| First clue erased | fail | -8.87618075168239e-06 | 1016 | Frequency Brier 0.2500194257, rule Brier 0.2500283019. Evaluation N=3561. |
| Second clue erased | fail | -5.10965263922358e-06 | 1016 | Frequency Brier 0.2500194257, rule Brier 0.2500245353. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.000222744641945882 | 1016 | Frequency Brier 0.2500194257, rule Brier 0.2502421703. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21181

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [a rightward spatial cue] and [the second target orientation code]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -4.9848186224416e-05 | 1016 | Frequency Brier 0.249482995, rule Brier 0.2495328431. Evaluation N=3561. |
| First clue erased | pass | 2.06792326415406e-06 | 1016 | Frequency Brier 0.249482995, rule Brier 0.249480927. Evaluation N=3561. |
| Second clue erased | fail | -6.83306467394451e-06 | 1016 | Frequency Brier 0.249482995, rule Brier 0.249489828. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.000629608257577158 | 1016 | Frequency Brier 0.249482995, rule Brier 0.2501126032. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21186

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -2.01471825516109e-05 | 992 | Frequency Brier 0.2500194257, rule Brier 0.2500395729. Evaluation N=3561. |
| First clue erased | pass | 0.000307477858802058 | 992 | Frequency Brier 0.2500194257, rule Brier 0.2497119478. Evaluation N=3561. |
| Second clue erased | fail | -0.000228108617297273 | 992 | Frequency Brier 0.2500194257, rule Brier 0.2502475343. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.0048408680548151 | 992 | Frequency Brier 0.2500194257, rule Brier 0.2548602937. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21191

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -7.61234870511607e-05 | 992 | Frequency Brier 0.249482995, rule Brier 0.2495591184. Evaluation N=3561. |
| First clue erased | fail | -6.12778525127256e-05 | 992 | Frequency Brier 0.249482995, rule Brier 0.2495442728. Evaluation N=3561. |
| Second clue erased | fail | -3.6725738877863e-05 | 992 | Frequency Brier 0.249482995, rule Brier 0.2495197207. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00203605206262128 | 992 | Frequency Brier 0.249482995, rule Brier 0.251519047. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21196

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 3.55030010446011e-06 | 995 | Frequency Brier 0.2500194257, rule Brier 0.2500158754. Evaluation N=3561. |
| First clue erased | pass | 2.71117509695884e-05 | 995 | Frequency Brier 0.2500194257, rule Brier 0.2499923139. Evaluation N=3561. |
| Second clue erased | fail | -1.71195244518807e-05 | 995 | Frequency Brier 0.2500194257, rule Brier 0.2500365452. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.000653126696776918 | 995 | Frequency Brier 0.2500194257, rule Brier 0.2506725524. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21201

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 3.53649972163195e-05 | 995 | Frequency Brier 0.249482995, rule Brier 0.24944763. Evaluation N=3561. |
| First clue erased | pass | 4.82002154221783e-05 | 995 | Frequency Brier 0.249482995, rule Brier 0.2494347947. Evaluation N=3561. |
| Second clue erased | fail | -1.92556085645557e-05 | 995 | Frequency Brier 0.249482995, rule Brier 0.2495022506. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00132780664672869 | 995 | Frequency Brier 0.249482995, rule Brier 0.2508108016. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21206

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [a rightward spatial cue] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 2.18234107096926e-05 | 191 | Frequency Brier 0.2500194257, rule Brier 0.2499976023. Evaluation N=3561. |
| First clue erased | pass | 3.05322319843482e-06 | 191 | Frequency Brier 0.2500194257, rule Brier 0.2500163725. Evaluation N=3561. |
| Second clue erased | fail | -3.93246921998047e-06 | 191 | Frequency Brier 0.2500194257, rule Brier 0.2500233582. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00031005057039124 | 191 | Frequency Brier 0.2500194257, rule Brier 0.2503294763. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21211

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [a rightward spatial cue] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -4.34631152212983e-05 | 191 | Frequency Brier 0.249482995, rule Brier 0.2495264581. Evaluation N=3561. |
| First clue erased | pass | 6.3586538130711e-06 | 191 | Frequency Brier 0.249482995, rule Brier 0.2494766363. Evaluation N=3561. |
| Second clue erased | pass | 2.74152560697516e-06 | 191 | Frequency Brier 0.249482995, rule Brier 0.2494802534. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.000572709796593768 | 191 | Frequency Brier 0.249482995, rule Brier 0.2500557047. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 21216

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -2.99228372174776e-06 | 1023 | Frequency Brier 0.2500194257, rule Brier 0.250022418. Evaluation N=3561. |
| First clue erased | fail | -3.80770783348083e-06 | 1023 | Frequency Brier 0.2500194257, rule Brier 0.2500232334. Evaluation N=3561. |
| Second clue erased | pass | 1.98733612627455e-06 | 1023 | Frequency Brier 0.2500194257, rule Brier 0.2500174384. Evaluation N=3561. |
| Worse erasure for each case | fail | -4.87507511970353e-05 | 1023 | Frequency Brier 0.2500194257, rule Brier 0.2500681764. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21221

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 4.0666429445807e-05 | 1023 | Frequency Brier 0.249482995, rule Brier 0.2494423285. Evaluation N=3561. |
| First clue erased | fail | -1.93133366870601e-05 | 1023 | Frequency Brier 0.249482995, rule Brier 0.2495023083. Evaluation N=3561. |
| Second clue erased | pass | 1.94461900340781e-06 | 1023 | Frequency Brier 0.249482995, rule Brier 0.2494810503. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.000828580497071213 | 1023 | Frequency Brier 0.249482995, rule Brier 0.2503115755. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21226

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000107975785761383 | 1013 | Frequency Brier 0.2500194257, rule Brier 0.2501274015. Evaluation N=3561. |
| First clue erased | fail | -0.00025075654374207 | 1013 | Frequency Brier 0.2500194257, rule Brier 0.2502701822. Evaluation N=3561. |
| Second clue erased | pass | 0.000101119480168554 | 1013 | Frequency Brier 0.2500194257, rule Brier 0.2499183062. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00435071159536099 | 1013 | Frequency Brier 0.2500194257, rule Brier 0.2543701373. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21231

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -2.33300868301423e-05 | 1013 | Frequency Brier 0.249482995, rule Brier 0.249506325. Evaluation N=3561. |
| First clue erased | pass | 2.80112690752843e-05 | 1013 | Frequency Brier 0.249482995, rule Brier 0.2494549837. Evaluation N=3561. |
| Second clue erased | pass | 2.04049683535934e-06 | 1013 | Frequency Brier 0.249482995, rule Brier 0.2494809545. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.000730961821990977 | 1013 | Frequency Brier 0.249482995, rule Brier 0.2502139568. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 21236

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [the second target orientation code] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -5.97870585141158e-05 | 190 | Frequency Brier 0.2500194257, rule Brier 0.2500792127. Evaluation N=3561. |
| First clue erased | fail | -1.67946650099227e-05 | 190 | Frequency Brier 0.2500194257, rule Brier 0.2500362204. Evaluation N=3561. |
| Second clue erased | pass | 1.62216664154613e-05 | 190 | Frequency Brier 0.2500194257, rule Brier 0.250003204. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.000766465662265736 | 190 | Frequency Brier 0.2500194257, rule Brier 0.2507858914. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21241

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [the second target orientation code] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -2.48280844853677e-05 | 190 | Frequency Brier 0.249482995, rule Brier 0.249507823. Evaluation N=3561. |
| First clue erased | pass | 6.28150222595214e-06 | 190 | Frequency Brier 0.249482995, rule Brier 0.2494767135. Evaluation N=3561. |
| Second clue erased | fail | -3.31745258830285e-06 | 190 | Frequency Brier 0.249482995, rule Brier 0.2494863124. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.000920376672060214 | 190 | Frequency Brier 0.249482995, rule Brier 0.2504033716. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21246

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000114585902308506 | 1030 | Frequency Brier 0.2500194257, rule Brier 0.2499048398. Evaluation N=3561. |
| First clue erased | pass | 9.1321152088264e-05 | 1030 | Frequency Brier 0.2500194257, rule Brier 0.2499281045. Evaluation N=3561. |
| Second clue erased | pass | 0.000195527236403453 | 1030 | Frequency Brier 0.2500194257, rule Brier 0.2498238985. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00272777347076997 | 1030 | Frequency Brier 0.2500194257, rule Brier 0.2527471992. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21251

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -4.10202364858891e-06 | 1030 | Frequency Brier 0.249482995, rule Brier 0.249487097. Evaluation N=3561. |
| First clue erased | pass | 7.00152885462491e-05 | 1030 | Frequency Brier 0.249482995, rule Brier 0.2494129797. Evaluation N=3561. |
| Second clue erased | fail | -6.37836787619195e-05 | 1030 | Frequency Brier 0.249482995, rule Brier 0.2495467786. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00218918519394876 | 1030 | Frequency Brier 0.249482995, rule Brier 0.2516721801. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21256

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000288037195333324 | 178 | Frequency Brier 0.2500194257, rule Brier 0.2503074629. Evaluation N=3561. |
| First clue erased | fail | -6.72686098356912e-05 | 178 | Frequency Brier 0.2500194257, rule Brier 0.2500866943. Evaluation N=3561. |
| Second clue erased | pass | 0.000122640736584356 | 178 | Frequency Brier 0.2500194257, rule Brier 0.249896785. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00310729522912401 | 178 | Frequency Brier 0.2500194257, rule Brier 0.2531267209. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21261

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000163277652001054 | 178 | Frequency Brier 0.249482995, rule Brier 0.2496462726. Evaluation N=3561. |
| First clue erased | fail | -9.93040875576223e-05 | 178 | Frequency Brier 0.249482995, rule Brier 0.249582299. Evaluation N=3561. |
| Second clue erased | fail | -3.12417287766098e-05 | 178 | Frequency Brier 0.249482995, rule Brier 0.2495142367. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00240500985107497 | 178 | Frequency Brier 0.249482995, rule Brier 0.2518880048. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21266

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 4.71998668316598e-05 | 206 | Frequency Brier 0.2500194257, rule Brier 0.2499722258. Evaluation N=3561. |
| First clue erased | fail | -2.12730138870465e-05 | 206 | Frequency Brier 0.2500194257, rule Brier 0.2500406987. Evaluation N=3561. |
| Second clue erased | pass | 4.38457018263616e-05 | 206 | Frequency Brier 0.2500194257, rule Brier 0.24997558. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00205449787423773 | 206 | Frequency Brier 0.2500194257, rule Brier 0.2520739236. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21271

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -1.07055131576828e-05 | 206 | Frequency Brier 0.249482995, rule Brier 0.2494937005. Evaluation N=3561. |
| First clue erased | fail | -1.3057995940452e-05 | 206 | Frequency Brier 0.249482995, rule Brier 0.2494960529. Evaluation N=3561. |
| Second clue erased | pass | 1.27376243101163e-05 | 206 | Frequency Brier 0.249482995, rule Brier 0.2494702573. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.000570326869207965 | 206 | Frequency Brier 0.249482995, rule Brier 0.2500533218. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21276

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [a rightward spatial cue] and [the second target orientation code]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -2.54954638945204e-06 | 2004 | Frequency Brier 0.2500194257, rule Brier 0.2500219752. Evaluation N=3561. |
| First clue erased | pass | 1.17225593349035e-06 | 2004 | Frequency Brier 0.2500194257, rule Brier 0.2500182534. Evaluation N=3561. |
| Second clue erased | fail | -4.68924090835099e-07 | 2004 | Frequency Brier 0.2500194257, rule Brier 0.2500198946. Evaluation N=3561. |
| Worse erasure for each case | fail | -2.72652493575887e-05 | 2004 | Frequency Brier 0.2500194257, rule Brier 0.2500466909. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21281

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [a rightward spatial cue] and [the second target orientation code]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 3.25509120267797e-05 | 2004 | Frequency Brier 0.249482995, rule Brier 0.249450444. Evaluation N=3561. |
| First clue erased | pass | 4.11271841332939e-07 | 2004 | Frequency Brier 0.249482995, rule Brier 0.2494825837. Evaluation N=3561. |
| Second clue erased | pass | 4.13344994038001e-07 | 2004 | Frequency Brier 0.249482995, rule Brier 0.2494825816. Evaluation N=3561. |
| Worse erasure for each case | fail | -6.45909606272754e-07 | 2004 | Frequency Brier 0.249482995, rule Brier 0.2494836409. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21286

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000130043851935713 | 1988 | Frequency Brier 0.2500194257, rule Brier 0.2501494695. Evaluation N=3561. |
| First clue erased | fail | -1.15797469796286e-06 | 1988 | Frequency Brier 0.2500194257, rule Brier 0.2500205837. Evaluation N=3561. |
| Second clue erased | pass | 5.62276136761852e-09 | 1988 | Frequency Brier 0.2500194257, rule Brier 0.2500194201. Evaluation N=3561. |
| Worse erasure for each case | fail | -1.55956455814565e-05 | 1988 | Frequency Brier 0.2500194257, rule Brier 0.2500350213. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21291

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 8.835598789253e-06 | 1988 | Frequency Brier 0.249482995, rule Brier 0.2494741594. Evaluation N=3561. |
| First clue erased | pass | 4.24922932840133e-07 | 1988 | Frequency Brier 0.249482995, rule Brier 0.24948257. Evaluation N=3561. |
| Second clue erased | pass | 4.05104684908508e-07 | 1988 | Frequency Brier 0.249482995, rule Brier 0.2494825898. Evaluation N=3561. |
| Worse erasure for each case | fail | -5.03388993572385e-07 | 1988 | Frequency Brier 0.249482995, rule Brier 0.2494834983. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21296

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -2.46171812255946e-05 | 2002 | Frequency Brier 0.2500194257, rule Brier 0.2500440429. Evaluation N=3561. |
| First clue erased | pass | 3.78189916772076e-07 | 2002 | Frequency Brier 0.2500194257, rule Brier 0.2500190475. Evaluation N=3561. |
| Second clue erased | fail | -2.65017075729013e-07 | 2002 | Frequency Brier 0.2500194257, rule Brier 0.2500196907. Evaluation N=3561. |
| Worse erasure for each case | fail | -1.2861330054903e-05 | 2002 | Frequency Brier 0.2500194257, rule Brier 0.250032287. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21301

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -3.60189728191573e-05 | 2002 | Frequency Brier 0.249482995, rule Brier 0.2495190139. Evaluation N=3561. |
| First clue erased | pass | 5.8597028884666e-07 | 2002 | Frequency Brier 0.249482995, rule Brier 0.249482409. Evaluation N=3561. |
| Second clue erased | pass | 3.38093382540317e-07 | 2002 | Frequency Brier 0.249482995, rule Brier 0.2494826569. Evaluation N=3561. |
| Worse erasure for each case | fail | -6.83865454842447e-06 | 2002 | Frequency Brier 0.249482995, rule Brier 0.2494898336. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 21306

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000228971557219626 | 2014 | Frequency Brier 0.2500194257, rule Brier 0.2502483972. Evaluation N=3561. |
| First clue erased | pass | 2.39888062969484e-07 | 391 | Frequency Brier 0.2500194257, rule Brier 0.2500191858. Evaluation N=3561. |
| Second clue erased | fail | -0.000107180570678767 | 2014 | Frequency Brier 0.2500194257, rule Brier 0.2501266063. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00308730391358664 | 391 | Frequency Brier 0.2500194257, rule Brier 0.2531067296. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21311

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000289889664102927 | 2014 | Frequency Brier 0.249482995, rule Brier 0.2497728846. Evaluation N=3561. |
| First clue erased | pass | 4.24239203766774e-08 | 391 | Frequency Brier 0.249482995, rule Brier 0.2494829525. Evaluation N=3561. |
| Second clue erased | fail | -0.000103971481265397 | 2014 | Frequency Brier 0.249482995, rule Brier 0.2495869664. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.0041312577305789 | 391 | Frequency Brier 0.249482995, rule Brier 0.2536142527. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21316

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 2.78937912340516e-05 | 1995 | Frequency Brier 0.2500194257, rule Brier 0.2499915319. Evaluation N=3561. |
| First clue erased | pass | 6.70949612202598e-07 | 1995 | Frequency Brier 0.2500194257, rule Brier 0.2500187547. Evaluation N=3561. |
| Second clue erased | fail | -5.71815877981052e-09 | 1995 | Frequency Brier 0.2500194257, rule Brier 0.2500194314. Evaluation N=3561. |
| Worse erasure for each case | fail | -7.58559545832593e-06 | 1995 | Frequency Brier 0.2500194257, rule Brier 0.2500270113. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21321

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -5.45159236494952e-05 | 1995 | Frequency Brier 0.249482995, rule Brier 0.2495375109. Evaluation N=3561. |
| First clue erased | pass | 4.31195496808368e-07 | 1995 | Frequency Brier 0.249482995, rule Brier 0.2494825638. Evaluation N=3561. |
| Second clue erased | pass | 4.05151854732111e-07 | 1995 | Frequency Brier 0.249482995, rule Brier 0.2494825898. Evaluation N=3561. |
| Worse erasure for each case | fail | -7.93405283694426e-07 | 1995 | Frequency Brier 0.249482995, rule Brier 0.2494837884. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 21326

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible. Failed — First clue erased, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 3.3930999795484e-05 | 2007 | Frequency Brier 0.2500194257, rule Brier 0.2499854947. Evaluation N=3561. |
| First clue erased | fail | -2.89867580105518e-07 | 2007 | Frequency Brier 0.2500194257, rule Brier 0.2500197156. Evaluation N=3561. |
| Second clue erased | fail | -6.19929750367287e-07 | 2007 | Frequency Brier 0.2500194257, rule Brier 0.2500200456. Evaluation N=3561. |
| Worse erasure for each case | fail | -1.62985963716444e-05 | 2007 | Frequency Brier 0.2500194257, rule Brier 0.2500357243. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 27 and UAD sphere coordinates (0.657534246575342, 0, -0.753424657534246).

## Phase 21331

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 6.97848351700892e-05 | 2007 | Frequency Brier 0.249482995, rule Brier 0.2494132101. Evaluation N=3561. |
| First clue erased | pass | 3.30486424338083e-07 | 2007 | Frequency Brier 0.249482995, rule Brier 0.2494826645. Evaluation N=3561. |
| Second clue erased | pass | 4.26086014942983e-07 | 2007 | Frequency Brier 0.249482995, rule Brier 0.2494825689. Evaluation N=3561. |
| Worse erasure for each case | fail | -3.51202334153422e-06 | 2007 | Frequency Brier 0.249482995, rule Brier 0.249486507. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21336

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [the second target orientation code] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000200912065072001 | 2004 | Frequency Brier 0.2500194257, rule Brier 0.2498185136. Evaluation N=3561. |
| First clue erased | fail | -3.93653049879372e-07 | 391 | Frequency Brier 0.2500194257, rule Brier 0.2500198193. Evaluation N=3561. |
| Second clue erased | pass | 0.000100510623330413 | 2004 | Frequency Brier 0.2500194257, rule Brier 0.2499189151. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00611968309681643 | 391 | Frequency Brier 0.2500194257, rule Brier 0.2561391088. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21341

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [the second target orientation code] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -4.27798797395518e-05 | 2004 | Frequency Brier 0.249482995, rule Brier 0.2495257748. Evaluation N=3561. |
| First clue erased | pass | 1.91140697158865e-07 | 391 | Frequency Brier 0.249482995, rule Brier 0.2494828038. Evaluation N=3561. |
| Second clue erased | fail | -1.0489968039179e-05 | 2004 | Frequency Brier 0.249482995, rule Brier 0.2494934849. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00240344050694782 | 391 | Frequency Brier 0.249482995, rule Brier 0.2518864355. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21346

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000128443191430239 | 1970 | Frequency Brier 0.2500194257, rule Brier 0.2498909825. Evaluation N=3561. |
| First clue erased | fail | -2.01492320606178e-08 | 1970 | Frequency Brier 0.2500194257, rule Brier 0.2500194458. Evaluation N=3561. |
| Second clue erased | pass | 1.24190852213157e-06 | 1970 | Frequency Brier 0.2500194257, rule Brier 0.2500181838. Evaluation N=3561. |
| Worse erasure for each case | fail | -1.44139032721702e-05 | 1970 | Frequency Brier 0.2500194257, rule Brier 0.2500338396. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21351

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -1.81250368380681e-06 | 1970 | Frequency Brier 0.249482995, rule Brier 0.2494848075. Evaluation N=3561. |
| First clue erased | pass | 4.00921594700954e-07 | 1970 | Frequency Brier 0.249482995, rule Brier 0.249482594. Evaluation N=3561. |
| Second clue erased | pass | 3.77311433097383e-07 | 1970 | Frequency Brier 0.249482995, rule Brier 0.2494826176. Evaluation N=3561. |
| Worse erasure for each case | fail | -9.87027331644796e-07 | 1970 | Frequency Brier 0.249482995, rule Brier 0.249483982. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 21356

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00031979392863965 | 1983 | Frequency Brier 0.2500194257, rule Brier 0.2496996318. Evaluation N=3561. |
| First clue erased | pass | 9.27744010059683e-07 | 391 | Frequency Brier 0.2500194257, rule Brier 0.2500184979. Evaluation N=3561. |
| Second clue erased | pass | 0.000259285280932858 | 1983 | Frequency Brier 0.2500194257, rule Brier 0.2497601404. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00392791451609159 | 391 | Frequency Brier 0.2500194257, rule Brier 0.2539473402. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21361

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 3.06669499408607e-06 | 1983 | Frequency Brier 0.249482995, rule Brier 0.2494799283. Evaluation N=3561. |
| First clue erased | pass | 4.29721551231665e-07 | 391 | Frequency Brier 0.249482995, rule Brier 0.2494825652. Evaluation N=3561. |
| Second clue erased | pass | 2.02701252310922e-06 | 1983 | Frequency Brier 0.249482995, rule Brier 0.2494809679. Evaluation N=3561. |
| Worse erasure for each case | fail | -7.77932237822077e-05 | 391 | Frequency Brier 0.249482995, rule Brier 0.2495607882. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21366

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 2.92878528064811e-05 | 1990 | Frequency Brier 0.2500194257, rule Brier 0.2499901378. Evaluation N=3561. |
| First clue erased | fail | -3.59051243181696e-07 | 391 | Frequency Brier 0.2500194257, rule Brier 0.2500197847. Evaluation N=3561. |
| Second clue erased | pass | 9.43449933904217e-05 | 1990 | Frequency Brier 0.2500194257, rule Brier 0.2499250807. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00296219204794196 | 391 | Frequency Brier 0.2500194257, rule Brier 0.2529816177. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21371

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 8.22044200149696e-05 | 1990 | Frequency Brier 0.249482995, rule Brier 0.2494007905. Evaluation N=3561. |
| First clue erased | pass | 8.81909014593951e-07 | 391 | Frequency Brier 0.249482995, rule Brier 0.249482113. Evaluation N=3561. |
| Second clue erased | pass | 8.43860562550203e-05 | 1990 | Frequency Brier 0.249482995, rule Brier 0.2493986089. Evaluation N=3561. |
| Worse erasure for each case | fail | -0.00285090990427703 | 391 | Frequency Brier 0.249482995, rule Brier 0.2523339049. Evaluation N=3561. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).
