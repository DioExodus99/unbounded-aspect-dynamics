# Rotary-pump movement · Prediction when a clue goes missing

Every heading opens one four-test series. Score means baseline Brier minus rule Brier.

## Phase 20876

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: both [at least one water contact] and [a contact state at least ten samples old]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00226846847177674 | 132 | Frequency Brier 0.08400537634, rule Brier 0.08173690787. Evaluation N=651. |
| First clue erased | pass | 0.00308746438522958 | 89 | Frequency Brier 0.08400537634, rule Brier 0.08091791196. Evaluation N=651. |
| Second clue erased | fail | -0.00235554536320264 | 132 | Frequency Brier 0.08400537634, rule Brier 0.08636092171. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00341748253625619 | 89 | Frequency Brier 0.08400537634, rule Brier 0.08742285888. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20881

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: both [at least one water contact] and [a contact state at least ten samples old]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00115046131714289 | 132 | Frequency Brier 0.2476760369, rule Brier 0.2465255755. Evaluation N=651. |
| First clue erased | pass | 0.000965555391194778 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2467104815. Evaluation N=651. |
| Second clue erased | fail | -0.000497976020332885 | 132 | Frequency Brier 0.2476760369, rule Brier 0.2481740129. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00741293288924319 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2550889698. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20886

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: both [at least one water contact] and [a motor angle of at least 25°]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0035446695954366 | 145 | Frequency Brier 0.08400537634, rule Brier 0.08046070675. Evaluation N=651. |
| First clue erased | pass | 0.00271583133398429 | 118 | Frequency Brier 0.08400537634, rule Brier 0.08128954501. Evaluation N=651. |
| Second clue erased | pass | 0.00316495803357424 | 132 | Frequency Brier 0.08400537634, rule Brier 0.08084041831. Evaluation N=651. |
| Worse erasure for each case | pass | 0.00251878362897337 | 118 | Frequency Brier 0.08400537634, rule Brier 0.08148659272. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20891

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: both [at least one water contact] and [a motor angle of at least 25°]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000812476484082697 | 145 | Frequency Brier 0.2476760369, rule Brier 0.2468635604. Evaluation N=651. |
| First clue erased | pass | 0.000308692966088625 | 118 | Frequency Brier 0.2476760369, rule Brier 0.2473673439. Evaluation N=651. |
| Second clue erased | pass | 0.000626256690831023 | 132 | Frequency Brier 0.2476760369, rule Brier 0.2470497802. Evaluation N=651. |
| Worse erasure for each case | fail | -0.000550922245502267 | 118 | Frequency Brier 0.2476760369, rule Brier 0.2482269591. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 20896

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: both [two or more protein contacts] and [a contact state at least ten samples old]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00467264723753183 | 173 | Frequency Brier 0.08400537634, rule Brier 0.07933272911. Evaluation N=651. |
| First clue erased | pass | 0.00477882375972105 | 89 | Frequency Brier 0.08400537634, rule Brier 0.07922655258. Evaluation N=651. |
| Second clue erased | pass | 0.00451793708738281 | 158 | Frequency Brier 0.08400537634, rule Brier 0.07948743926. Evaluation N=651. |
| Worse erasure for each case | pass | 0.00403062628715833 | 89 | Frequency Brier 0.08400537634, rule Brier 0.07997475006. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20901

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: both [two or more protein contacts] and [a contact state at least ten samples old]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000260594104487755 | 173 | Frequency Brier 0.2476760369, rule Brier 0.247936631. Evaluation N=651. |
| First clue erased | fail | -0.0003706148990964 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2480466518. Evaluation N=651. |
| Second clue erased | fail | -0.000343638586175171 | 158 | Frequency Brier 0.2476760369, rule Brier 0.2480196755. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00143109983999576 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2491071367. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20906

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00267341409846339 | 146 | Frequency Brier 0.08400537634, rule Brier 0.08133196225. Evaluation N=651. |
| First clue erased | fail | -0.00245692918333529 | 118 | Frequency Brier 0.08400537634, rule Brier 0.08646230553. Evaluation N=651. |
| Second clue erased | pass | 0.00360837167034242 | 89 | Frequency Brier 0.08400537634, rule Brier 0.08039700467. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00369456994122634 | 89 | Frequency Brier 0.08400537634, rule Brier 0.08769994629. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 20911

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: both [a contact state at least ten samples old] and [a motor angle of at least 25°]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000364223408875347 | 146 | Frequency Brier 0.2476760369, rule Brier 0.2480402603. Evaluation N=651. |
| First clue erased | pass | 0.000154270568725356 | 118 | Frequency Brier 0.2476760369, rule Brier 0.2475217663. Evaluation N=651. |
| Second clue erased | fail | -0.000215807408808666 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2478918443. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00216484626789798 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2498408831. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 20916

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: both [a contact state at least ten samples old] and [water fraction q of at least one half]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00163948603407603 | 104 | Frequency Brier 0.08400537634, rule Brier 0.08236589031. Evaluation N=651. |
| First clue erased | fail | -0.00205643428028397 | 104 | Frequency Brier 0.08400537634, rule Brier 0.08606181062. Evaluation N=651. |
| Second clue erased | pass | 0.00218678472817396 | 89 | Frequency Brier 0.08400537634, rule Brier 0.08181859162. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00280610971944079 | 89 | Frequency Brier 0.08400537634, rule Brier 0.08681148606. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 20921

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: both [a contact state at least ten samples old] and [water fraction q of at least one half]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000811460542130854 | 104 | Frequency Brier 0.2476760369, rule Brier 0.2468645763. Evaluation N=651. |
| First clue erased | fail | -0.000280238278238004 | 104 | Frequency Brier 0.2476760369, rule Brier 0.2479562751. Evaluation N=651. |
| Second clue erased | pass | 0.000568505051982277 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2471075318. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00431856187898214 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2519945987. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 20926

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: at least one of [at least one water contact] and [a contact state at least ten samples old]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Too little support — Both clues visible, First clue erased, Second clue erased, Worse erasure for each case. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | insufficient | — | 4 | Smallest required support 4. Evaluation N=651. |
| First clue erased | insufficient | — | 4 | Smallest required support 4. Evaluation N=651. |
| Second clue erased | insufficient | — | 4 | Smallest required support 4. Evaluation N=651. |
| Worse erasure for each case | insufficient | — | 4 | Smallest required support 4. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 20931

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: at least one of [at least one water contact] and [a contact state at least ten samples old]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Too little support — Both clues visible, First clue erased, Second clue erased, Worse erasure for each case. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | insufficient | — | 4 | Smallest required support 4. Evaluation N=651. |
| First clue erased | insufficient | — | 4 | Smallest required support 4. Evaluation N=651. |
| Second clue erased | insufficient | — | 4 | Smallest required support 4. Evaluation N=651. |
| Worse erasure for each case | insufficient | — | 4 | Smallest required support 4. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 20936

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: at least one of [at least one water contact] and [a motor angle of at least 25°]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00234331640833073 | 105 | Frequency Brier 0.08400537634, rule Brier 0.08166205994. Evaluation N=651. |
| First clue erased | pass | 0.00232390983638571 | 105 | Frequency Brier 0.08400537634, rule Brier 0.08168146651. Evaluation N=651. |
| Second clue erased | pass | 0.00235533279446563 | 105 | Frequency Brier 0.08400537634, rule Brier 0.08165004355. Evaluation N=651. |
| Worse erasure for each case | pass | 0.00227785605810338 | 105 | Frequency Brier 0.08400537634, rule Brier 0.08172752029. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20941

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: at least one of [at least one water contact] and [a motor angle of at least 25°]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -6.63204005646456e-05 | 105 | Frequency Brier 0.2476760369, rule Brier 0.2477423573. Evaluation N=651. |
| First clue erased | pass | 0.000254728335630172 | 105 | Frequency Brier 0.2476760369, rule Brier 0.2474213085. Evaluation N=651. |
| Second clue erased | pass | 0.00070095814510987 | 105 | Frequency Brier 0.2476760369, rule Brier 0.2469750787. Evaluation N=651. |
| Worse erasure for each case | fail | -0.000995194698460489 | 105 | Frequency Brier 0.2476760369, rule Brier 0.2486712316. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 20946

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0120108184091084 | 71 | Frequency Brier 0.08400537634, rule Brier 0.07199455793. Evaluation N=651. |
| First clue erased | pass | 0.0104711979755123 | 71 | Frequency Brier 0.08400537634, rule Brier 0.07353417837. Evaluation N=651. |
| Second clue erased | pass | 0.00531070643571543 | 71 | Frequency Brier 0.08400537634, rule Brier 0.07869466991. Evaluation N=651. |
| Worse erasure for each case | fail | -4.41073853092999e-05 | 71 | Frequency Brier 0.08400537634, rule Brier 0.08404948373. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 20951

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: at least one of [two or more protein contacts] and [a contact state at least ten samples old]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00224571121937858 | 71 | Frequency Brier 0.2476760369, rule Brier 0.2454303256. Evaluation N=651. |
| First clue erased | pass | 0.00152560120500952 | 71 | Frequency Brier 0.2476760369, rule Brier 0.2461504357. Evaluation N=651. |
| Second clue erased | pass | 0.000650505042900651 | 71 | Frequency Brier 0.2476760369, rule Brier 0.2470255318. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00288789463136738 | 71 | Frequency Brier 0.2476760369, rule Brier 0.2505639315. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 20956

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Too little support — Both clues visible, First clue erased, Second clue erased, Worse erasure for each case. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | insufficient | — | 4 | Smallest required support 4. Evaluation N=651. |
| First clue erased | insufficient | — | 4 | Smallest required support 4. Evaluation N=651. |
| Second clue erased | insufficient | — | 4 | Smallest required support 4. Evaluation N=651. |
| Worse erasure for each case | insufficient | — | 4 | Smallest required support 4. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 20961

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: at least one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Too little support — Both clues visible, First clue erased, Second clue erased, Worse erasure for each case. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | insufficient | — | 4 | Smallest required support 4. Evaluation N=651. |
| First clue erased | insufficient | — | 4 | Smallest required support 4. Evaluation N=651. |
| Second clue erased | insufficient | — | 4 | Smallest required support 4. Evaluation N=651. |
| Worse erasure for each case | insufficient | — | 4 | Smallest required support 4. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 20966

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: exactly one of [at least one water contact] and [a contact state at least ten samples old]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00236735170633742 | 136 | Frequency Brier 0.08400537634, rule Brier 0.08163802464. Evaluation N=651. |
| First clue erased | pass | 0.00289982560436942 | 89 | Frequency Brier 0.08400537634, rule Brier 0.08110555074. Evaluation N=651. |
| Second clue erased | fail | -0.00227655832629622 | 132 | Frequency Brier 0.08400537634, rule Brier 0.08628193467. Evaluation N=651. |
| Worse erasure for each case | fail | -0.0032730029162983 | 89 | Frequency Brier 0.08400537634, rule Brier 0.08727837926. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20971

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: exactly one of [at least one water contact] and [a contact state at least ten samples old]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00173648341915067 | 136 | Frequency Brier 0.2476760369, rule Brier 0.2459395534. Evaluation N=651. |
| First clue erased | pass | 0.00122560075639733 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2464504361. Evaluation N=651. |
| Second clue erased | fail | -0.000777144664596774 | 132 | Frequency Brier 0.2476760369, rule Brier 0.2484531815. Evaluation N=651. |
| Worse erasure for each case | fail | -0.0102428352596998 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2579188721. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20976

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: exactly one of [at least one water contact] and [a motor angle of at least 25°]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000522929295920516 | 40 | Frequency Brier 0.08400537634, rule Brier 0.08348244705. Evaluation N=651. |
| First clue erased | pass | 0.000134079304962717 | 40 | Frequency Brier 0.08400537634, rule Brier 0.08387129704. Evaluation N=651. |
| Second clue erased | pass | 0.000422026348494017 | 40 | Frequency Brier 0.08400537634, rule Brier 0.08358335. Evaluation N=651. |
| Worse erasure for each case | pass | 7.19037568448627e-05 | 40 | Frequency Brier 0.08400537634, rule Brier 0.08393347259. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20981

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: exactly one of [at least one water contact] and [a motor angle of at least 25°]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000626289401729568 | 40 | Frequency Brier 0.2476760369, rule Brier 0.2483023263. Evaluation N=651. |
| First clue erased | pass | 7.2666070535049e-05 | 40 | Frequency Brier 0.2476760369, rule Brier 0.2476033708. Evaluation N=651. |
| Second clue erased | fail | -5.20760922268493e-05 | 40 | Frequency Brier 0.2476760369, rule Brier 0.247728113. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00107742459607285 | 40 | Frequency Brier 0.2476760369, rule Brier 0.2487534615. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 20986

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0014800058088007 | 105 | Frequency Brier 0.08400537634, rule Brier 0.08252537054. Evaluation N=651. |
| First clue erased | pass | 0.000846787362650328 | 89 | Frequency Brier 0.08400537634, rule Brier 0.08315858898. Evaluation N=651. |
| Second clue erased | fail | -0.00180463695824876 | 105 | Frequency Brier 0.08400537634, rule Brier 0.0858100133. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00225464425310072 | 89 | Frequency Brier 0.08400537634, rule Brier 0.0862600206. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20991

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: exactly one of [two or more protein contacts] and [a contact state at least ten samples old]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00152258580915873 | 105 | Frequency Brier 0.2476760369, rule Brier 0.2461534511. Evaluation N=651. |
| First clue erased | pass | 0.000384332436542845 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2472917044. Evaluation N=651. |
| Second clue erased | fail | -0.000700095250276311 | 105 | Frequency Brier 0.2476760369, rule Brier 0.2483761321. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00531425386232023 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2529902907. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20996

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00278237604584002 | 150 | Frequency Brier 0.08400537634, rule Brier 0.0812230003. Evaluation N=651. |
| First clue erased | fail | -0.00236405311332215 | 118 | Frequency Brier 0.08400537634, rule Brier 0.08636942946. Evaluation N=651. |
| Second clue erased | pass | 0.00342067542989682 | 89 | Frequency Brier 0.08400537634, rule Brier 0.08058470091. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00352910920833933 | 89 | Frequency Brier 0.08400537634, rule Brier 0.08753448555. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21001

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: exactly one of [a contact state at least ten samples old] and [a motor angle of at least 25°]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000409340098875915 | 150 | Frequency Brier 0.2476760369, rule Brier 0.2472666968. Evaluation N=651. |
| First clue erased | pass | 2.34486445767346e-05 | 118 | Frequency Brier 0.2476760369, rule Brier 0.2476525882. Evaluation N=651. |
| Second clue erased | pass | 0.00026765706741172 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2474083798. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00127647873534129 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2489525156. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21006

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00176469746630087 | 108 | Frequency Brier 0.08400537634, rule Brier 0.08224067888. Evaluation N=651. |
| First clue erased | fail | -0.00199914053984207 | 108 | Frequency Brier 0.08400537634, rule Brier 0.08600451688. Evaluation N=651. |
| Second clue erased | pass | 0.00200563935921796 | 89 | Frequency Brier 0.08400537634, rule Brier 0.08199973698. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00269791808710165 | 89 | Frequency Brier 0.08400537634, rule Brier 0.08670329443. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21011

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: exactly one of [a contact state at least ten samples old] and [water fraction q of at least one half]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00148962538095168 | 108 | Frequency Brier 0.2476760369, rule Brier 0.2461864115. Evaluation N=651. |
| First clue erased | fail | -0.000572111878100967 | 108 | Frequency Brier 0.2476760369, rule Brier 0.2482481487. Evaluation N=651. |
| Second clue erased | pass | 0.000828048561385991 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2468479883. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00722606723286287 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2549021041. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21016

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: [at least one water contact] with [a contact state at least ten samples old] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0108463458470078 | 85 | Frequency Brier 0.08400537634, rule Brier 0.0731590305. Evaluation N=651. |
| First clue erased | pass | 0.0104728478647077 | 85 | Frequency Brier 0.08400537634, rule Brier 0.07353252848. Evaluation N=651. |
| Second clue erased | pass | 0.00322832968096286 | 85 | Frequency Brier 0.08400537634, rule Brier 0.08077704666. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00294979769059736 | 85 | Frequency Brier 0.08400537634, rule Brier 0.08695517403. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21021

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: [at least one water contact] with [a contact state at least ten samples old] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00300550474770633 | 85 | Frequency Brier 0.2476760369, rule Brier 0.2446705321. Evaluation N=651. |
| First clue erased | pass | 0.00262452042461234 | 85 | Frequency Brier 0.2476760369, rule Brier 0.2450515164. Evaluation N=651. |
| Second clue erased | pass | 0.000559528082684196 | 85 | Frequency Brier 0.2476760369, rule Brier 0.2471165088. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00918336589964994 | 85 | Frequency Brier 0.2476760369, rule Brier 0.2568594028. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21026

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: [at least one water contact] with [a motor angle of at least 25°] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000145491995483998 | 13 | Frequency Brier 0.08400537634, rule Brier 0.08385988435. Evaluation N=651. |
| First clue erased | pass | 0.000149326386569781 | 13 | Frequency Brier 0.08400537634, rule Brier 0.08385604996. Evaluation N=651. |
| Second clue erased | pass | 0.0001341598479076 | 13 | Frequency Brier 0.08400537634, rule Brier 0.0838712165. Evaluation N=651. |
| Worse erasure for each case | pass | 0.000131040794668968 | 13 | Frequency Brier 0.08400537634, rule Brier 0.08387433555. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21031

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: [at least one water contact] with [a motor angle of at least 25°] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000472145551661834 | 13 | Frequency Brier 0.2476760369, rule Brier 0.2472038913. Evaluation N=651. |
| First clue erased | pass | 0.000221583487875793 | 13 | Frequency Brier 0.2476760369, rule Brier 0.2474544534. Evaluation N=651. |
| Second clue erased | fail | -5.74307454140333e-06 | 13 | Frequency Brier 0.2476760369, rule Brier 0.2476817799. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00265963150441509 | 13 | Frequency Brier 0.2476760369, rule Brier 0.2503356684. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21036

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: [two or more protein contacts] with [a contact state at least ten samples old] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000171191322069289 | 18 | Frequency Brier 0.08400537634, rule Brier 0.08383418502. Evaluation N=651. |
| First clue erased | fail | -0.000125814339961103 | 18 | Frequency Brier 0.08400537634, rule Brier 0.08413119068. Evaluation N=651. |
| Second clue erased | pass | 0.000235018710489629 | 18 | Frequency Brier 0.08400537634, rule Brier 0.08377035763. Evaluation N=651. |
| Worse erasure for each case | fail | -0.000186704073462454 | 18 | Frequency Brier 0.08400537634, rule Brier 0.08419208042. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21041

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: [two or more protein contacts] with [a contact state at least ten samples old] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.0010730223403731 | 18 | Frequency Brier 0.2476760369, rule Brier 0.2487490592. Evaluation N=651. |
| First clue erased | pass | 0.000854050088688385 | 18 | Frequency Brier 0.2476760369, rule Brier 0.2468219868. Evaluation N=651. |
| Second clue erased | fail | -0.000234378393524942 | 18 | Frequency Brier 0.2476760369, rule Brier 0.2479104153. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00431464544265495 | 18 | Frequency Brier 0.2476760369, rule Brier 0.2519906823. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21046

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00255860025019417 | 114 | Frequency Brier 0.08400537634, rule Brier 0.08144677609. Evaluation N=651. |
| First clue erased | pass | 0.00256515657845141 | 114 | Frequency Brier 0.08400537634, rule Brier 0.08144021977. Evaluation N=651. |
| Second clue erased | pass | 0.00248898405688311 | 89 | Frequency Brier 0.08400537634, rule Brier 0.08151639229. Evaluation N=651. |
| Worse erasure for each case | pass | 0.00220082613990331 | 89 | Frequency Brier 0.08400537634, rule Brier 0.0818045502. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21051

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: [a contact state at least ten samples old] with [a motor angle of at least 25°] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -7.33142583592139e-06 | 114 | Frequency Brier 0.2476760369, rule Brier 0.2476833683. Evaluation N=651. |
| First clue erased | pass | 0.000246100280960254 | 114 | Frequency Brier 0.2476760369, rule Brier 0.2474299366. Evaluation N=651. |
| Second clue erased | pass | 0.00121489856206675 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2464611383. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00529957891927965 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2529756158. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 21056

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00399704100113525 | 156 | Frequency Brier 0.08400537634, rule Brier 0.08000833534. Evaluation N=651. |
| First clue erased | pass | 0.00407437264782956 | 156 | Frequency Brier 0.08400537634, rule Brier 0.0799310037. Evaluation N=651. |
| Second clue erased | pass | 0.00401441396036907 | 89 | Frequency Brier 0.08400537634, rule Brier 0.07999096238. Evaluation N=651. |
| Worse erasure for each case | pass | 0.00367641346302512 | 89 | Frequency Brier 0.08400537634, rule Brier 0.08032896288. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21061

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: [a contact state at least ten samples old] with [water fraction q of at least one half] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000386470510030656 | 156 | Frequency Brier 0.2476760369, rule Brier 0.2472895664. Evaluation N=651. |
| First clue erased | pass | 0.000473910651716314 | 156 | Frequency Brier 0.2476760369, rule Brier 0.2472021262. Evaluation N=651. |
| Second clue erased | pass | 0.000649340730771247 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2470266961. Evaluation N=651. |
| Worse erasure for each case | fail | -0.00129937049462989 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2489754074. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21066

Rotary-pump movement. Outcome: a protein-contact state change in the next five nanoseconds. Rule: [a contact state at least ten samples old] with [at least one water contact] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00301517289941014 | 128 | Frequency Brier 0.08400537634, rule Brier 0.08099020344. Evaluation N=651. |
| First clue erased | pass | 0.0029479381247933 | 89 | Frequency Brier 0.08400537634, rule Brier 0.08105743822. Evaluation N=651. |
| Second clue erased | pass | 0.00302380950486618 | 128 | Frequency Brier 0.08400537634, rule Brier 0.08098156684. Evaluation N=651. |
| Worse erasure for each case | pass | 0.00265540118797586 | 89 | Frequency Brier 0.08400537634, rule Brier 0.08134997516. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? a protein-contact state change in the next five nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21071

Rotary-pump movement. Outcome: positive net motor rotation across the preceding three nanoseconds. Rule: [a contact state at least ten samples old] with [at least one water contact] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000172146113278399 | 128 | Frequency Brier 0.2476760369, rule Brier 0.2475038908. Evaluation N=651. |
| First clue erased | pass | 0.000219300845788695 | 89 | Frequency Brier 0.2476760369, rule Brier 0.247456736. Evaluation N=651. |
| Second clue erased | pass | 0.000192439347381335 | 128 | Frequency Brier 0.2476760369, rule Brier 0.2474835975. Evaluation N=651. |
| Worse erasure for each case | fail | -0.000364863872493987 | 89 | Frequency Brier 0.2476760369, rule Brier 0.2480409007. Evaluation N=651. |

**Who** supplied the observations? Rotary-pump movement. **What** was tested? positive net motor rotation across the preceding three nanoseconds. **Where** can the source be traced? `results/pump_state/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Run 5 calibrates and run 35 evaluates. Rotation is a retrospective target. Contact loss and return are pooled as state changes. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).
