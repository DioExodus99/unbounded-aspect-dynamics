# Fault-tolerant follow-up questions · Prediction when a clue goes missing

Every heading opens one four-test series. Score means baseline Brier minus rule Brier.

## Phase 22876

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [an even-count probe] and [a four-or-more threshold]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.014036681905368 | 1053 | Frequency Brier 0.131420705, rule Brier 0.1173840231. Evaluation N=4067. |
| First clue erased | pass | 0.000794305875803869 | 1053 | Frequency Brier 0.131420705, rule Brier 0.1306263992. Evaluation N=4067. |
| Second clue erased | pass | 0.0118435009547529 | 1053 | Frequency Brier 0.131420705, rule Brier 0.1195772041. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.010141881280557 | 1053 | Frequency Brier 0.131420705, rule Brier 0.1415625863. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22881

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [an even-count probe] and [a four-or-more threshold]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0116854365938616 | 1053 | Frequency Brier 0.2025208135, rule Brier 0.1908353769. Evaluation N=4067. |
| First clue erased | fail | -0.002951668720514 | 1053 | Frequency Brier 0.2025208135, rule Brier 0.2054724822. Evaluation N=4067. |
| Second clue erased | pass | 0.0165059454414861 | 1053 | Frequency Brier 0.2025208135, rule Brier 0.186014868. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.0194542342815645 | 1053 | Frequency Brier 0.2025208135, rule Brier 0.2219750477. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 22886

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [an even-count probe] and [a central-band probe for counts two through five]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.010277956597174 | 1008 | Frequency Brier 0.131420705, rule Brier 0.1211427484. Evaluation N=4067. |
| First clue erased | pass | 0.00100215835683801 | 1008 | Frequency Brier 0.131420705, rule Brier 0.1304185467. Evaluation N=4067. |
| Second clue erased | pass | 0.0101038971456386 | 1008 | Frequency Brier 0.131420705, rule Brier 0.1213168079. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.00794108251572676 | 1008 | Frequency Brier 0.131420705, rule Brier 0.1393617876. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22891

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [an even-count probe] and [a central-band probe for counts two through five]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0119374003629864 | 1008 | Frequency Brier 0.2025208135, rule Brier 0.1905834131. Evaluation N=4067. |
| First clue erased | fail | -0.00103417086908805 | 1008 | Frequency Brier 0.2025208135, rule Brier 0.2035549843. Evaluation N=4067. |
| Second clue erased | pass | 0.0158107659782415 | 1008 | Frequency Brier 0.2025208135, rule Brier 0.1867100475. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.0171277454518109 | 1008 | Frequency Brier 0.2025208135, rule Brier 0.2196485589. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 22896

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [an even-count probe] and [a divisibility-by-three probe]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0235362302175963 | 1030 | Frequency Brier 0.131420705, rule Brier 0.1078844748. Evaluation N=4067. |
| First clue erased | pass | 0.00806150427584351 | 1030 | Frequency Brier 0.131420705, rule Brier 0.1233592008. Evaluation N=4067. |
| Second clue erased | pass | 0.0136038174003941 | 1030 | Frequency Brier 0.131420705, rule Brier 0.1178168876. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.0105797195016251 | 1030 | Frequency Brier 0.131420705, rule Brier 0.1420004245. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22901

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [an even-count probe] and [a divisibility-by-three probe]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0474845935409899 | 1030 | Frequency Brier 0.2025208135, rule Brier 0.1550362199. Evaluation N=4067. |
| First clue erased | pass | 0.0269689550679885 | 1030 | Frequency Brier 0.2025208135, rule Brier 0.1755518584. Evaluation N=4067. |
| Second clue erased | pass | 0.0239335269696687 | 1030 | Frequency Brier 0.2025208135, rule Brier 0.1785872865. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.0233068756499381 | 1030 | Frequency Brier 0.2025208135, rule Brier 0.2258276891. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22906

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [an even-count probe] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0104411052590582 | 1060 | Frequency Brier 0.131420705, rule Brier 0.1209795998. Evaluation N=4067. |
| First clue erased | pass | 0.000956900380049364 | 1060 | Frequency Brier 0.131420705, rule Brier 0.1304638047. Evaluation N=4067. |
| Second clue erased | pass | 0.0108986389069288 | 1060 | Frequency Brier 0.131420705, rule Brier 0.1205220661. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.00953618142675183 | 1060 | Frequency Brier 0.131420705, rule Brier 0.1409568865. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22911

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [an even-count probe] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0531822037971261 | 1060 | Frequency Brier 0.2025208135, rule Brier 0.1493386097. Evaluation N=4067. |
| First clue erased | pass | 0.0307008182258192 | 1060 | Frequency Brier 0.2025208135, rule Brier 0.1718199952. Evaluation N=4067. |
| Second clue erased | pass | 0.0242612004645338 | 1060 | Frequency Brier 0.2025208135, rule Brier 0.178259613. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.022006983838909 | 1060 | Frequency Brier 0.2025208135, rule Brier 0.2245277973. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22916

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [a four-or-more threshold] and [a central-band probe for counts two through five]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00250366345207112 | 1038 | Frequency Brier 0.131420705, rule Brier 0.1289170416. Evaluation N=4067. |
| First clue erased | pass | 0.00121661539028631 | 1038 | Frequency Brier 0.131420705, rule Brier 0.1302040896. Evaluation N=4067. |
| Second clue erased | pass | 0.00139607644454251 | 1038 | Frequency Brier 0.131420705, rule Brier 0.1300246286. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.00527019815689078 | 1038 | Frequency Brier 0.131420705, rule Brier 0.1366909032. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22921

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [a four-or-more threshold] and [a central-band probe for counts two through five]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000342068735768031 | 1038 | Frequency Brier 0.2025208135, rule Brier 0.2021787447. Evaluation N=4067. |
| First clue erased | pass | 0.00033469696400068 | 1038 | Frequency Brier 0.2025208135, rule Brier 0.2021861165. Evaluation N=4067. |
| Second clue erased | pass | 0.000104577060973832 | 1038 | Frequency Brier 0.2025208135, rule Brier 0.2024162364. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.00339737967226769 | 1038 | Frequency Brier 0.2025208135, rule Brier 0.2059181931. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22926

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [a four-or-more threshold] and [a divisibility-by-three probe]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00672638887010195 | 1038 | Frequency Brier 0.131420705, rule Brier 0.1246943162. Evaluation N=4067. |
| First clue erased | pass | 0.00695202730869203 | 1038 | Frequency Brier 0.131420705, rule Brier 0.1244686777. Evaluation N=4067. |
| Second clue erased | pass | 0.00140890455083251 | 1038 | Frequency Brier 0.131420705, rule Brier 0.1300118005. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.0104245116233641 | 1038 | Frequency Brier 0.131420705, rule Brier 0.1418452167. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22931

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [a four-or-more threshold] and [a divisibility-by-three probe]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0114797571012413 | 1038 | Frequency Brier 0.2025208135, rule Brier 0.1910410564. Evaluation N=4067. |
| First clue erased | pass | 0.0187057674635794 | 1038 | Frequency Brier 0.2025208135, rule Brier 0.183815046. Evaluation N=4067. |
| Second clue erased | fail | -0.00321091566918028 | 1038 | Frequency Brier 0.2025208135, rule Brier 0.2057317291. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.0203061161150823 | 1038 | Frequency Brier 0.2025208135, rule Brier 0.2228269296. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22936

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0027511829540785 | 1078 | Frequency Brier 0.131420705, rule Brier 0.1286695221. Evaluation N=4067. |
| First clue erased | pass | 0.00137504547930029 | 1078 | Frequency Brier 0.131420705, rule Brier 0.1300456596. Evaluation N=4067. |
| Second clue erased | pass | 0.00152652927666563 | 1078 | Frequency Brier 0.131420705, rule Brier 0.1298941758. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.00642391776611403 | 1078 | Frequency Brier 0.131420705, rule Brier 0.1378446228. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22941

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0131189231309354 | 1078 | Frequency Brier 0.2025208135, rule Brier 0.1894018903. Evaluation N=4067. |
| First clue erased | pass | 0.0200659983632672 | 1078 | Frequency Brier 0.2025208135, rule Brier 0.1824548151. Evaluation N=4067. |
| Second clue erased | fail | -0.0031621501159565 | 1078 | Frequency Brier 0.2025208135, rule Brier 0.2056829636. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.0190935234001289 | 1078 | Frequency Brier 0.2025208135, rule Brier 0.2216143369. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22946

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00759870209502381 | 1024 | Frequency Brier 0.131420705, rule Brier 0.1238220029. Evaluation N=4067. |
| First clue erased | pass | 0.00592071685683862 | 1024 | Frequency Brier 0.131420705, rule Brier 0.1254999882. Evaluation N=4067. |
| Second clue erased | pass | 0.00129927286376796 | 1024 | Frequency Brier 0.131420705, rule Brier 0.1301214322. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.00722142386303193 | 1024 | Frequency Brier 0.131420705, rule Brier 0.1386421289. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22951

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0132511874520697 | 1024 | Frequency Brier 0.2025208135, rule Brier 0.189269626. Evaluation N=4067. |
| First clue erased | pass | 0.0167818545546953 | 1024 | Frequency Brier 0.2025208135, rule Brier 0.1857389589. Evaluation N=4067. |
| Second clue erased | fail | -0.000801391538967855 | 1024 | Frequency Brier 0.2025208135, rule Brier 0.203322205. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.0162605107731677 | 1024 | Frequency Brier 0.2025208135, rule Brier 0.2187813242. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22956

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00155557856154126 | 1045 | Frequency Brier 0.131420705, rule Brier 0.1298651265. Evaluation N=4067. |
| First clue erased | pass | 0.00104739335373441 | 1045 | Frequency Brier 0.131420705, rule Brier 0.1303733117. Evaluation N=4067. |
| Second clue erased | pass | 0.00101675687533018 | 1045 | Frequency Brier 0.131420705, rule Brier 0.1304039482. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.00394501540437972 | 1045 | Frequency Brier 0.131420705, rule Brier 0.1353657204. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22961

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0158498707584585 | 1045 | Frequency Brier 0.2025208135, rule Brier 0.1866709427. Evaluation N=4067. |
| First clue erased | pass | 0.0183672476244111 | 1045 | Frequency Brier 0.2025208135, rule Brier 0.1841535658. Evaluation N=4067. |
| Second clue erased | fail | -0.00090977214462365 | 1045 | Frequency Brier 0.2025208135, rule Brier 0.2034305856. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.0155195208216502 | 1045 | Frequency Brier 0.2025208135, rule Brier 0.2180403343. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22966

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00596558208459341 | 1023 | Frequency Brier 0.131420705, rule Brier 0.125455123. Evaluation N=4067. |
| First clue erased | pass | 0.00142373839896331 | 1023 | Frequency Brier 0.131420705, rule Brier 0.1299969666. Evaluation N=4067. |
| Second clue erased | pass | 0.00592417031640058 | 1023 | Frequency Brier 0.131420705, rule Brier 0.1254965347. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.00751689298169902 | 1023 | Frequency Brier 0.131420705, rule Brier 0.138937598. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22971

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0579016490010391 | 1023 | Frequency Brier 0.2025208135, rule Brier 0.1446191645. Evaluation N=4067. |
| First clue erased | pass | 0.0310862027862421 | 1023 | Frequency Brier 0.2025208135, rule Brier 0.1714346107. Evaluation N=4067. |
| Second clue erased | pass | 0.0276669564718238 | 1023 | Frequency Brier 0.2025208135, rule Brier 0.174853857. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.020871518513997 | 1023 | Frequency Brier 0.2025208135, rule Brier 0.223392332. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22976

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [an even-count probe] and [a four-or-more threshold]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00444449573768743 | 1027 | Frequency Brier 0.131420705, rule Brier 0.1269762093. Evaluation N=4067. |
| First clue erased | pass | 0.00161220199696757 | 1027 | Frequency Brier 0.131420705, rule Brier 0.129808503. Evaluation N=4067. |
| Second clue erased | pass | 0.00868574751512863 | 1027 | Frequency Brier 0.131420705, rule Brier 0.1227349575. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.0053988534290223 | 1027 | Frequency Brier 0.131420705, rule Brier 0.1368195585. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22981

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [an even-count probe] and [a four-or-more threshold]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00746373424655628 | 1027 | Frequency Brier 0.2025208135, rule Brier 0.1950570792. Evaluation N=4067. |
| First clue erased | fail | -0.0020831167482212 | 1027 | Frequency Brier 0.2025208135, rule Brier 0.2046039302. Evaluation N=4067. |
| Second clue erased | pass | 0.0147679065042164 | 1027 | Frequency Brier 0.2025208135, rule Brier 0.187752907. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.0163894692489515 | 1027 | Frequency Brier 0.2025208135, rule Brier 0.2189102827. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 22986

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [an even-count probe] and [a central-band probe for counts two through five]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00608745774176855 | 1011 | Frequency Brier 0.131420705, rule Brier 0.1253332473. Evaluation N=4067. |
| First clue erased | pass | 0.00130203995113998 | 1011 | Frequency Brier 0.131420705, rule Brier 0.1301186651. Evaluation N=4067. |
| Second clue erased | pass | 0.00852764878285739 | 1011 | Frequency Brier 0.131420705, rule Brier 0.1228930563. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.00565768162642705 | 1011 | Frequency Brier 0.131420705, rule Brier 0.1370783867. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22991

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [an even-count probe] and [a central-band probe for counts two through five]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00967214248297307 | 1011 | Frequency Brier 0.2025208135, rule Brier 0.192848671. Evaluation N=4067. |
| First clue erased | fail | -0.000207132663481602 | 1011 | Frequency Brier 0.2025208135, rule Brier 0.2027279461. Evaluation N=4067. |
| Second clue erased | pass | 0.0135350030275601 | 1011 | Frequency Brier 0.2025208135, rule Brier 0.1889858104. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.0131727571507935 | 1011 | Frequency Brier 0.2025208135, rule Brier 0.2156935706. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 22996

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [an even-count probe] and [a divisibility-by-three probe]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00792096469355866 | 1044 | Frequency Brier 0.131420705, rule Brier 0.1234997403. Evaluation N=4067. |
| First clue erased | pass | 0.00668516673079214 | 1044 | Frequency Brier 0.131420705, rule Brier 0.1247355383. Evaluation N=4067. |
| Second clue erased | pass | 0.0099546256354502 | 1044 | Frequency Brier 0.131420705, rule Brier 0.1214660794. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.00375170355784674 | 1044 | Frequency Brier 0.131420705, rule Brier 0.1351724086. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 23001

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [an even-count probe] and [a divisibility-by-three probe]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0260551225848039 | 1044 | Frequency Brier 0.2025208135, rule Brier 0.1764656909. Evaluation N=4067. |
| First clue erased | pass | 0.0228368138543265 | 1044 | Frequency Brier 0.2025208135, rule Brier 0.1796839996. Evaluation N=4067. |
| Second clue erased | pass | 0.0209046331052883 | 1044 | Frequency Brier 0.2025208135, rule Brier 0.1816161804. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.0139547272078868 | 1044 | Frequency Brier 0.2025208135, rule Brier 0.2164755407. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 23006

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0064741960948502 | 1008 | Frequency Brier 0.131420705, rule Brier 0.1249465089. Evaluation N=4067. |
| First clue erased | pass | 0.00138752687828331 | 1008 | Frequency Brier 0.131420705, rule Brier 0.1300331782. Evaluation N=4067. |
| Second clue erased | pass | 0.00869387948868461 | 1008 | Frequency Brier 0.131420705, rule Brier 0.1227268255. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.00636474596079115 | 1008 | Frequency Brier 0.131420705, rule Brier 0.137785451. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 23011

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0271954042498941 | 1008 | Frequency Brier 0.2025208135, rule Brier 0.1753254092. Evaluation N=4067. |
| First clue erased | pass | 0.0252078946838921 | 1008 | Frequency Brier 0.2025208135, rule Brier 0.1773129188. Evaluation N=4067. |
| Second clue erased | pass | 0.0203341332707645 | 1008 | Frequency Brier 0.2025208135, rule Brier 0.1821866802. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.0116072504211601 | 1008 | Frequency Brier 0.2025208135, rule Brier 0.2141280639. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 23016

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00147774544588342 | 1033 | Frequency Brier 0.131420705, rule Brier 0.1299429596. Evaluation N=4067. |
| First clue erased | pass | 0.00108547408145235 | 1033 | Frequency Brier 0.131420705, rule Brier 0.130335231. Evaluation N=4067. |
| Second clue erased | pass | 0.00125118721348821 | 1033 | Frequency Brier 0.131420705, rule Brier 0.1301695178. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.00422004579384436 | 1033 | Frequency Brier 0.131420705, rule Brier 0.1356407508. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 23021

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000383019814624658 | 1033 | Frequency Brier 0.2025208135, rule Brier 0.2021377936. Evaluation N=4067. |
| First clue erased | pass | 0.000445139995339183 | 1033 | Frequency Brier 0.2025208135, rule Brier 0.2020756735. Evaluation N=4067. |
| Second clue erased | pass | 9.50794614256456e-05 | 1033 | Frequency Brier 0.2025208135, rule Brier 0.202425734. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.0052946791378069 | 1033 | Frequency Brier 0.2025208135, rule Brier 0.2078154926. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 23026

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00459180594200817 | 1044 | Frequency Brier 0.131420705, rule Brier 0.1268288991. Evaluation N=4067. |
| First clue erased | pass | 0.00526579312434117 | 1044 | Frequency Brier 0.131420705, rule Brier 0.1261549119. Evaluation N=4067. |
| Second clue erased | pass | 0.00162247848169023 | 1044 | Frequency Brier 0.131420705, rule Brier 0.1297982266. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.00621390818069864 | 1044 | Frequency Brier 0.131420705, rule Brier 0.1376346132. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 23031

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0101955231074478 | 1044 | Frequency Brier 0.2025208135, rule Brier 0.1923252904. Evaluation N=4067. |
| First clue erased | pass | 0.0164277077383273 | 1044 | Frequency Brier 0.2025208135, rule Brier 0.1860931057. Evaluation N=4067. |
| Second clue erased | fail | -0.0023240507453465 | 1044 | Frequency Brier 0.2025208135, rule Brier 0.2048448642. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.0170044001818322 | 1044 | Frequency Brier 0.2025208135, rule Brier 0.2195252136. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 23036

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00148625041130274 | 1018 | Frequency Brier 0.131420705, rule Brier 0.1299344546. Evaluation N=4067. |
| First clue erased | pass | 0.00121543548652531 | 1018 | Frequency Brier 0.131420705, rule Brier 0.1302052696. Evaluation N=4067. |
| Second clue erased | pass | 0.00131551283519865 | 1018 | Frequency Brier 0.131420705, rule Brier 0.1301051922. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.00469950852001469 | 1018 | Frequency Brier 0.131420705, rule Brier 0.1361202136. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 23041

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0122808923952443 | 1018 | Frequency Brier 0.2025208135, rule Brier 0.1902399211. Evaluation N=4067. |
| First clue erased | pass | 0.0189849402467575 | 1018 | Frequency Brier 0.2025208135, rule Brier 0.1835358732. Evaluation N=4067. |
| Second clue erased | fail | -0.00249566712445073 | 1018 | Frequency Brier 0.2025208135, rule Brier 0.2050164806. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.0170168263992796 | 1018 | Frequency Brier 0.2025208135, rule Brier 0.2195376399. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 23046

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00339482925761161 | 1059 | Frequency Brier 0.131420705, rule Brier 0.1280258758. Evaluation N=4067. |
| First clue erased | pass | 0.00501859971622604 | 1059 | Frequency Brier 0.131420705, rule Brier 0.1264021053. Evaluation N=4067. |
| Second clue erased | pass | 0.00133871360403615 | 1059 | Frequency Brier 0.131420705, rule Brier 0.1300819914. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.00546591240706612 | 1059 | Frequency Brier 0.131420705, rule Brier 0.1368866174. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 23051

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0115415745355409 | 1059 | Frequency Brier 0.2025208135, rule Brier 0.1909792389. Evaluation N=4067. |
| First clue erased | pass | 0.016573174974122 | 1059 | Frequency Brier 0.2025208135, rule Brier 0.1859476385. Evaluation N=4067. |
| Second clue erased | fail | -0.000777946954715919 | 1059 | Frequency Brier 0.2025208135, rule Brier 0.2032987604. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.016065712992572 | 1059 | Frequency Brier 0.2025208135, rule Brier 0.2185865265. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 23056

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00193981451067901 | 1014 | Frequency Brier 0.131420705, rule Brier 0.1294808905. Evaluation N=4067. |
| First clue erased | pass | 0.00109729108036699 | 1014 | Frequency Brier 0.131420705, rule Brier 0.130323414. Evaluation N=4067. |
| Second clue erased | pass | 0.00102739665520923 | 1014 | Frequency Brier 0.131420705, rule Brier 0.1303933084. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.00410148262837645 | 1014 | Frequency Brier 0.131420705, rule Brier 0.1355221877. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 23061

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0122272078062104 | 1014 | Frequency Brier 0.2025208135, rule Brier 0.1902936057. Evaluation N=4067. |
| First clue erased | pass | 0.0184733748422914 | 1014 | Frequency Brier 0.2025208135, rule Brier 0.1840474386. Evaluation N=4067. |
| Second clue erased | fail | -0.0007063382315394 | 1014 | Frequency Brier 0.2025208135, rule Brier 0.2032271517. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.0146918183175032 | 1014 | Frequency Brier 0.2025208135, rule Brier 0.2172126318. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 23066

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00482009813309239 | 1003 | Frequency Brier 0.131420705, rule Brier 0.1266006069. Evaluation N=4067. |
| First clue erased | pass | 0.00142731756733233 | 1003 | Frequency Brier 0.131420705, rule Brier 0.1299933875. Evaluation N=4067. |
| Second clue erased | pass | 0.00562341736531793 | 1003 | Frequency Brier 0.131420705, rule Brier 0.1257972877. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.00705400194987954 | 1003 | Frequency Brier 0.131420705, rule Brier 0.138474707. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 23071

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.027347400079874 | 1003 | Frequency Brier 0.2025208135, rule Brier 0.1751734134. Evaluation N=4067. |
| First clue erased | pass | 0.0250966907787802 | 1003 | Frequency Brier 0.2025208135, rule Brier 0.1774241227. Evaluation N=4067. |
| Second clue erased | pass | 0.0220717565904519 | 1003 | Frequency Brier 0.2025208135, rule Brier 0.1804490569. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.00935084511923379 | 1003 | Frequency Brier 0.2025208135, rule Brier 0.2118716586. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 23076

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [an even-count probe] and [a four-or-more threshold]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00185389085848864 | 2044 | Frequency Brier 0.131420705, rule Brier 0.1295668142. Evaluation N=4067. |
| First clue erased | pass | 1.26775026646486e-05 | 2044 | Frequency Brier 0.131420705, rule Brier 0.1314080275. Evaluation N=4067. |
| Second clue erased | pass | 7.32656490604611e-05 | 2044 | Frequency Brier 0.131420705, rule Brier 0.1313474394. Evaluation N=4067. |
| Worse erasure for each case | fail | -3.36591061564917e-05 | 2044 | Frequency Brier 0.131420705, rule Brier 0.1314543641. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 23081

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [an even-count probe] and [a four-or-more threshold]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000288557636724363 | 2044 | Frequency Brier 0.2025208135, rule Brier 0.2022322558. Evaluation N=4067. |
| First clue erased | pass | 1.80282823669664e-06 | 2044 | Frequency Brier 0.2025208135, rule Brier 0.2025190106. Evaluation N=4067. |
| Second clue erased | pass | 3.52717691972093e-05 | 2044 | Frequency Brier 0.2025208135, rule Brier 0.2024855417. Evaluation N=4067. |
| Worse erasure for each case | fail | -2.52947577524809e-05 | 2044 | Frequency Brier 0.2025208135, rule Brier 0.2025461082. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 23086

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0004106172174278 | 2019 | Frequency Brier 0.131420705, rule Brier 0.1310100878. Evaluation N=4067. |
| First clue erased | pass | 5.12113681086501e-06 | 2019 | Frequency Brier 0.131420705, rule Brier 0.1314155839. Evaluation N=4067. |
| Second clue erased | fail | -2.41055030118786e-05 | 2019 | Frequency Brier 0.131420705, rule Brier 0.1314448105. Evaluation N=4067. |
| Worse erasure for each case | fail | -3.71643376255726e-05 | 2019 | Frequency Brier 0.131420705, rule Brier 0.1314578694. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 23091

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 1.86487427231152e-05 | 2019 | Frequency Brier 0.2025208135, rule Brier 0.2025021647. Evaluation N=4067. |
| First clue erased | pass | 4.08584163585912e-06 | 2019 | Frequency Brier 0.2025208135, rule Brier 0.2025167276. Evaluation N=4067. |
| Second clue erased | fail | -3.13757156030769e-05 | 2019 | Frequency Brier 0.2025208135, rule Brier 0.2025521892. Evaluation N=4067. |
| Worse erasure for each case | fail | -5.52577748528793e-05 | 2019 | Frequency Brier 0.2025208135, rule Brier 0.2025760712. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 23096

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [an even-count probe] and [a divisibility-by-three probe]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00316066133848666 | 2050 | Frequency Brier 0.131420705, rule Brier 0.1282600437. Evaluation N=4067. |
| First clue erased | pass | 4.68015634899899e-05 | 2039 | Frequency Brier 0.131420705, rule Brier 0.1313739035. Evaluation N=4067. |
| Second clue erased | fail | -0.000159422740968335 | 2050 | Frequency Brier 0.131420705, rule Brier 0.1315801278. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.000240741727418226 | 2039 | Frequency Brier 0.131420705, rule Brier 0.1316614468. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 23101

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [an even-count probe] and [a divisibility-by-three probe]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00246062541422826 | 2050 | Frequency Brier 0.2025208135, rule Brier 0.200060188. Evaluation N=4067. |
| First clue erased | pass | 7.36114845556468e-05 | 2039 | Frequency Brier 0.2025208135, rule Brier 0.202447202. Evaluation N=4067. |
| Second clue erased | fail | -0.000171507086801831 | 2050 | Frequency Brier 0.2025208135, rule Brier 0.2026923205. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.000271760319554837 | 2039 | Frequency Brier 0.2025208135, rule Brier 0.2027925738. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 23106

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000265273460603427 | 2056 | Frequency Brier 0.131420705, rule Brier 0.1311554316. Evaluation N=4067. |
| First clue erased | pass | 7.50166648150197e-06 | 2019 | Frequency Brier 0.131420705, rule Brier 0.1314132034. Evaluation N=4067. |
| Second clue erased | pass | 0.000118346069327646 | 2053 | Frequency Brier 0.131420705, rule Brier 0.131302359. Evaluation N=4067. |
| Worse erasure for each case | fail | -6.67283676206443e-05 | 2019 | Frequency Brier 0.131420705, rule Brier 0.1314874334. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 23111

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00291230354954286 | 2056 | Frequency Brier 0.2025208135, rule Brier 0.1996085099. Evaluation N=4067. |
| First clue erased | pass | 9.48725528246985e-05 | 2019 | Frequency Brier 0.2025208135, rule Brier 0.2024259409. Evaluation N=4067. |
| Second clue erased | pass | 0.000391860560268242 | 2053 | Frequency Brier 0.2025208135, rule Brier 0.2021289529. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.000249974913480472 | 2019 | Frequency Brier 0.2025208135, rule Brier 0.2027707884. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 23116

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 9.24315575274448e-05 | 2053 | Frequency Brier 0.131420705, rule Brier 0.1313282735. Evaluation N=4067. |
| First clue erased | pass | 3.72037675386294e-06 | 2050 | Frequency Brier 0.131420705, rule Brier 0.1314169847. Evaluation N=4067. |
| Second clue erased | fail | -3.38373248404134e-06 | 2045 | Frequency Brier 0.131420705, rule Brier 0.1314240888. Evaluation N=4067. |
| Worse erasure for each case | fail | -1.44321399839775e-05 | 2045 | Frequency Brier 0.131420705, rule Brier 0.1314351372. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 23121

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -3.83925402135943e-05 | 2053 | Frequency Brier 0.2025208135, rule Brier 0.202559206. Evaluation N=4067. |
| First clue erased | fail | -2.16337305392056e-06 | 2050 | Frequency Brier 0.2025208135, rule Brier 0.2025229768. Evaluation N=4067. |
| Second clue erased | pass | 1.49947958530405e-06 | 2045 | Frequency Brier 0.2025208135, rule Brier 0.202519314. Evaluation N=4067. |
| Worse erasure for each case | fail | -2.44154823026421e-05 | 2045 | Frequency Brier 0.2025208135, rule Brier 0.2025452289. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 23126

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -3.48073112814984e-05 | 2042 | Frequency Brier 0.131420705, rule Brier 0.1314555123. Evaluation N=4067. |
| First clue erased | pass | 4.10656368607099e-05 | 2039 | Frequency Brier 0.131420705, rule Brier 0.1313796394. Evaluation N=4067. |
| Second clue erased | fail | -2.53746394601739e-05 | 2042 | Frequency Brier 0.131420705, rule Brier 0.1314460797. Evaluation N=4067. |
| Worse erasure for each case | fail | -7.53561973179107e-05 | 2039 | Frequency Brier 0.131420705, rule Brier 0.1314960612. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 23131

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -3.02403778275062e-05 | 2042 | Frequency Brier 0.2025208135, rule Brier 0.2025510538. Evaluation N=4067. |
| First clue erased | pass | 4.04408323618211e-05 | 2039 | Frequency Brier 0.2025208135, rule Brier 0.2024803726. Evaluation N=4067. |
| Second clue erased | fail | -2.65334033264231e-06 | 2042 | Frequency Brier 0.2025208135, rule Brier 0.2025234668. Evaluation N=4067. |
| Worse erasure for each case | fail | -4.44605540894649e-05 | 2039 | Frequency Brier 0.2025208135, rule Brier 0.202565274. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 23136

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000127259594991963 | 2028 | Frequency Brier 0.131420705, rule Brier 0.1312934454. Evaluation N=4067. |
| First clue erased | pass | 6.32060123456624e-06 | 2019 | Frequency Brier 0.131420705, rule Brier 0.1314143844. Evaluation N=4067. |
| Second clue erased | pass | 1.80602456818224e-05 | 2028 | Frequency Brier 0.131420705, rule Brier 0.1314026448. Evaluation N=4067. |
| Worse erasure for each case | fail | -4.75949984446722e-05 | 2019 | Frequency Brier 0.131420705, rule Brier 0.1314683. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 23141

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -5.19852360661155e-05 | 2028 | Frequency Brier 0.2025208135, rule Brier 0.2025727987. Evaluation N=4067. |
| First clue erased | pass | 2.61440500005927e-05 | 2019 | Frequency Brier 0.2025208135, rule Brier 0.2024946694. Evaluation N=4067. |
| Second clue erased | pass | 4.34219012843129e-06 | 2028 | Frequency Brier 0.2025208135, rule Brier 0.2025164713. Evaluation N=4067. |
| Worse erasure for each case | fail | -5.83872746112435e-05 | 2019 | Frequency Brier 0.2025208135, rule Brier 0.2025792007. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 23146

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible. Failed — First clue erased, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00050508289687079 | 2041 | Frequency Brier 0.131420705, rule Brier 0.1309156221. Evaluation N=4067. |
| First clue erased | fail | -1.30517366276062e-05 | 2039 | Frequency Brier 0.131420705, rule Brier 0.1314337568. Evaluation N=4067. |
| Second clue erased | fail | -1.04164891088221e-05 | 2041 | Frequency Brier 0.131420705, rule Brier 0.1314311215. Evaluation N=4067. |
| Worse erasure for each case | fail | -4.71290351702625e-05 | 2039 | Frequency Brier 0.131420705, rule Brier 0.1314678341. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 27 and UAD sphere coordinates (0.657534246575342, 0, -0.753424657534246).

## Phase 23151

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 5.94005202086967e-06 | 2041 | Frequency Brier 0.2025208135, rule Brier 0.2025148734. Evaluation N=4067. |
| First clue erased | fail | -3.08902144696699e-08 | 2039 | Frequency Brier 0.2025208135, rule Brier 0.2025208444. Evaluation N=4067. |
| Second clue erased | pass | 4.50456253103804e-07 | 2041 | Frequency Brier 0.2025208135, rule Brier 0.202520363. Evaluation N=4067. |
| Worse erasure for each case | fail | -1.30196559625095e-06 | 2039 | Frequency Brier 0.2025208135, rule Brier 0.2025221154. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 23156

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 1.01605221417833e-05 | 2059 | Frequency Brier 0.131420705, rule Brier 0.1314105445. Evaluation N=4067. |
| First clue erased | pass | 2.71606706320204e-07 | 2019 | Frequency Brier 0.131420705, rule Brier 0.1314204334. Evaluation N=4067. |
| Second clue erased | fail | -2.14044087112897e-06 | 2050 | Frequency Brier 0.131420705, rule Brier 0.1314228455. Evaluation N=4067. |
| Worse erasure for each case | fail | -7.6564895929998e-06 | 2019 | Frequency Brier 0.131420705, rule Brier 0.1314283615. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 23161

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 5.57122880115724e-05 | 2059 | Frequency Brier 0.2025208135, rule Brier 0.2024651012. Evaluation N=4067. |
| First clue erased | fail | -3.84620242166456e-06 | 2019 | Frequency Brier 0.2025208135, rule Brier 0.2025246597. Evaluation N=4067. |
| Second clue erased | pass | 2.64933822774482e-06 | 2050 | Frequency Brier 0.2025208135, rule Brier 0.2025181641. Evaluation N=4067. |
| Worse erasure for each case | fail | -1.82864788818293e-05 | 2019 | Frequency Brier 0.2025208135, rule Brier 0.2025390999. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 23166

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 2.69074805807623e-05 | 2026 | Frequency Brier 0.131420705, rule Brier 0.1313937976. Evaluation N=4067. |
| First clue erased | fail | -2.52049417293065e-06 | 2019 | Frequency Brier 0.131420705, rule Brier 0.1314232255. Evaluation N=4067. |
| Second clue erased | pass | 9.92667712162998e-06 | 2026 | Frequency Brier 0.131420705, rule Brier 0.1314107784. Evaluation N=4067. |
| Worse erasure for each case | fail | -1.15390661032944e-05 | 2019 | Frequency Brier 0.131420705, rule Brier 0.1314322441. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 23171

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00412586532834061 | 2026 | Frequency Brier 0.2025208135, rule Brier 0.1983949481. Evaluation N=4067. |
| First clue erased | fail | -0.000270330103648131 | 2019 | Frequency Brier 0.2025208135, rule Brier 0.2027911436. Evaluation N=4067. |
| Second clue erased | pass | 0.00047625563815254 | 2026 | Frequency Brier 0.2025208135, rule Brier 0.2020445578. Evaluation N=4067. |
| Worse erasure for each case | fail | -0.000489402081821577 | 2019 | Frequency Brier 0.2025208135, rule Brier 0.2030102155. Evaluation N=4067. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).
