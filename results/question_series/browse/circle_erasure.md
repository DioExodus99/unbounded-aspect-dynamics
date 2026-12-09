# Conflicting circular answers · Prediction when a clue goes missing

Every heading opens one four-test series. Score means baseline Brier minus rule Brier.

## Phase 22276

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: both [four or more marked directions] and [a neighboring pair 30° apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00659848087489884 | 13 | Frequency Brier 0.05541192435, rule Brier 0.04881344347. Evaluation N=189. |
| First clue erased | fail | -0.00238421201505668 | 10 | Frequency Brier 0.05541192435, rule Brier 0.05779613636. Evaluation N=189. |
| Second clue erased | pass | 0.0116660679004996 | 8 | Frequency Brier 0.05541192435, rule Brier 0.04374585645. Evaluation N=189. |
| Worse erasure for each case | fail | -0.00414018891006745 | 8 | Frequency Brier 0.05541192435, rule Brier 0.05955211326. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 22281

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: both [four or more marked directions] and [a neighboring pair 30° apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0127942066900305 | 13 | Frequency Brier 0.157694869, rule Brier 0.1449006623. Evaluation N=189. |
| First clue erased | pass | 0.0105396698318795 | 10 | Frequency Brier 0.157694869, rule Brier 0.1471551991. Evaluation N=189. |
| Second clue erased | pass | 0.0115224925773436 | 8 | Frequency Brier 0.157694869, rule Brier 0.1461723764. Evaluation N=189. |
| Worse erasure for each case | pass | 0.00315248016005723 | 8 | Frequency Brier 0.157694869, rule Brier 0.1545423888. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22286

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: both [four or more marked directions] and [an antipodal pair]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.011604578112579 | 29 | Frequency Brier 0.05541192435, rule Brier 0.04380734623. Evaluation N=189. |
| First clue erased | pass | 0.0124837163680851 | 28 | Frequency Brier 0.05541192435, rule Brier 0.04292820798. Evaluation N=189. |
| Second clue erased | pass | 0.00806400636799674 | 8 | Frequency Brier 0.05541192435, rule Brier 0.04734791798. Evaluation N=189. |
| Worse erasure for each case | pass | 0.00511242856642085 | 8 | Frequency Brier 0.05541192435, rule Brier 0.05029949578. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22291

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: both [four or more marked directions] and [an antipodal pair]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0294904682807998 | 29 | Frequency Brier 0.157694869, rule Brier 0.1282044007. Evaluation N=189. |
| First clue erased | pass | 0.0163030994626268 | 28 | Frequency Brier 0.157694869, rule Brier 0.1413917695. Evaluation N=189. |
| Second clue erased | pass | 0.0158034870367599 | 8 | Frequency Brier 0.157694869, rule Brier 0.1418913819. Evaluation N=189. |
| Worse erasure for each case | fail | -0.0172096404268747 | 8 | Frequency Brier 0.157694869, rule Brier 0.1749045094. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22296

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: both [four or more marked directions] and [an equally spaced triple]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00190283449494079 | 65 | Frequency Brier 0.05541192435, rule Brier 0.05350908985. Evaluation N=189. |
| First clue erased | pass | 0.00189788811214699 | 65 | Frequency Brier 0.05541192435, rule Brier 0.05351403624. Evaluation N=189. |
| Second clue erased | pass | 0.00142762262686938 | 8 | Frequency Brier 0.05541192435, rule Brier 0.05398430172. Evaluation N=189. |
| Worse erasure for each case | pass | 0.000562183204297677 | 8 | Frequency Brier 0.05541192435, rule Brier 0.05484974114. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22301

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: both [four or more marked directions] and [an equally spaced triple]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0209183397838404 | 65 | Frequency Brier 0.157694869, rule Brier 0.1367765292. Evaluation N=189. |
| First clue erased | pass | 0.0206722503018296 | 65 | Frequency Brier 0.157694869, rule Brier 0.1370226187. Evaluation N=189. |
| Second clue erased | pass | 0.00495573781555758 | 8 | Frequency Brier 0.157694869, rule Brier 0.1527391311. Evaluation N=189. |
| Worse erasure for each case | fail | -0.00693903542494628 | 8 | Frequency Brier 0.157694869, rule Brier 0.1646339044. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22306

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: both [four or more marked directions] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00752167886119524 | 16 | Frequency Brier 0.05541192435, rule Brier 0.04789024549. Evaluation N=189. |
| First clue erased | pass | 0.00229544573532876 | 13 | Frequency Brier 0.05541192435, rule Brier 0.05311647861. Evaluation N=189. |
| Second clue erased | pass | 0.0106405155742081 | 8 | Frequency Brier 0.05541192435, rule Brier 0.04477140877. Evaluation N=189. |
| Worse erasure for each case | pass | 0.00055350501510322 | 8 | Frequency Brier 0.05541192435, rule Brier 0.05485841933. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22311

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: both [four or more marked directions] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0108691116401434 | 16 | Frequency Brier 0.157694869, rule Brier 0.1468257573. Evaluation N=189. |
| First clue erased | pass | 0.00783636092359602 | 13 | Frequency Brier 0.157694869, rule Brier 0.149858508. Evaluation N=189. |
| Second clue erased | pass | 0.00779655293690351 | 8 | Frequency Brier 0.157694869, rule Brier 0.149898316. Evaluation N=189. |
| Worse erasure for each case | pass | 0.00201197008014248 | 8 | Frequency Brier 0.157694869, rule Brier 0.1556828989. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22316

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: both [a neighboring pair 30° apart] and [an antipodal pair]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0101339902389437 | 34 | Frequency Brier 0.05541192435, rule Brier 0.04527793411. Evaluation N=189. |
| First clue erased | pass | 0.0109657687141626 | 28 | Frequency Brier 0.05541192435, rule Brier 0.04444615563. Evaluation N=189. |
| Second clue erased | pass | 0.00125837608030737 | 10 | Frequency Brier 0.05541192435, rule Brier 0.05415354827. Evaluation N=189. |
| Worse erasure for each case | fail | -0.000385925518539609 | 10 | Frequency Brier 0.05541192435, rule Brier 0.05579784987. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22321

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: both [a neighboring pair 30° apart] and [an antipodal pair]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0231827180503275 | 34 | Frequency Brier 0.157694869, rule Brier 0.1345121509. Evaluation N=189. |
| First clue erased | pass | 0.0164000580210397 | 28 | Frequency Brier 0.157694869, rule Brier 0.1412948109. Evaluation N=189. |
| Second clue erased | pass | 0.012919594803221 | 10 | Frequency Brier 0.157694869, rule Brier 0.1447752742. Evaluation N=189. |
| Worse erasure for each case | fail | -0.0133557566955133 | 10 | Frequency Brier 0.157694869, rule Brier 0.1710506257. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22326

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: both [a neighboring pair 30° apart] and [an equally spaced triple]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00184057114654316 | 64 | Frequency Brier 0.05541192435, rule Brier 0.0535713532. Evaluation N=189. |
| First clue erased | pass | 0.00186227005492467 | 64 | Frequency Brier 0.05541192435, rule Brier 0.05354965429. Evaluation N=189. |
| Second clue erased | pass | 0.000524259925645906 | 10 | Frequency Brier 0.05541192435, rule Brier 0.05488766442. Evaluation N=189. |
| Worse erasure for each case | fail | -0.000280741274901061 | 10 | Frequency Brier 0.05541192435, rule Brier 0.05569266562. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22331

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: both [a neighboring pair 30° apart] and [an equally spaced triple]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0218429879621266 | 64 | Frequency Brier 0.157694869, rule Brier 0.135851881. Evaluation N=189. |
| First clue erased | pass | 0.0221184512281938 | 64 | Frequency Brier 0.157694869, rule Brier 0.1355764177. Evaluation N=189. |
| Second clue erased | pass | 0.00513403984715144 | 10 | Frequency Brier 0.157694869, rule Brier 0.1525608291. Evaluation N=189. |
| Worse erasure for each case | fail | -0.00837787051693722 | 10 | Frequency Brier 0.157694869, rule Brier 0.1660727395. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22336

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: both [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00253616453062301 | 17 | Frequency Brier 0.05541192435, rule Brier 0.05287575982. Evaluation N=189. |
| First clue erased | pass | 0.0024962939307179 | 13 | Frequency Brier 0.05541192435, rule Brier 0.05291563042. Evaluation N=189. |
| Second clue erased | pass | 0.00129039654468325 | 10 | Frequency Brier 0.05541192435, rule Brier 0.0541215278. Evaluation N=189. |
| Worse erasure for each case | fail | -0.000711267950709048 | 10 | Frequency Brier 0.05541192435, rule Brier 0.0561231923. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22341

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: both [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0104927445505761 | 17 | Frequency Brier 0.157694869, rule Brier 0.1472021244. Evaluation N=189. |
| First clue erased | pass | 0.00672660259937558 | 13 | Frequency Brier 0.157694869, rule Brier 0.1509682664. Evaluation N=189. |
| Second clue erased | pass | 0.00626980447861603 | 10 | Frequency Brier 0.157694869, rule Brier 0.1514250645. Evaluation N=189. |
| Worse erasure for each case | pass | 0.000101926775703115 | 10 | Frequency Brier 0.157694869, rule Brier 0.1575929422. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22346

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: both [an antipodal pair] and [an equally spaced triple]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00163780157814863 | 56 | Frequency Brier 0.05541192435, rule Brier 0.05377412277. Evaluation N=189. |
| First clue erased | pass | 0.00157217746820496 | 56 | Frequency Brier 0.05541192435, rule Brier 0.05383974688. Evaluation N=189. |
| Second clue erased | pass | 0.00179372893729386 | 28 | Frequency Brier 0.05541192435, rule Brier 0.05361819541. Evaluation N=189. |
| Worse erasure for each case | pass | 0.00119289252435786 | 28 | Frequency Brier 0.05541192435, rule Brier 0.05421903182. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22351

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: both [an antipodal pair] and [an equally spaced triple]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.024035686301165 | 56 | Frequency Brier 0.157694869, rule Brier 0.1336591827. Evaluation N=189. |
| First clue erased | pass | 0.0215359008100531 | 56 | Frequency Brier 0.157694869, rule Brier 0.1361589682. Evaluation N=189. |
| Second clue erased | pass | 0.00732684958264443 | 28 | Frequency Brier 0.157694869, rule Brier 0.1503680194. Evaluation N=189. |
| Worse erasure for each case | fail | -0.00458292205183927 | 28 | Frequency Brier 0.157694869, rule Brier 0.162277791. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22356

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: both [an antipodal pair] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00894798805323722 | 37 | Frequency Brier 0.05541192435, rule Brier 0.04646393629. Evaluation N=189. |
| First clue erased | pass | 0.00256638464027027 | 13 | Frequency Brier 0.05541192435, rule Brier 0.05284553971. Evaluation N=189. |
| Second clue erased | pass | 0.0101422209851375 | 28 | Frequency Brier 0.05541192435, rule Brier 0.04526970336. Evaluation N=189. |
| Worse erasure for each case | pass | 0.000424698230475036 | 13 | Frequency Brier 0.05541192435, rule Brier 0.05498722612. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22361

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: both [an antipodal pair] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0302029692524564 | 37 | Frequency Brier 0.157694869, rule Brier 0.1274918997. Evaluation N=189. |
| First clue erased | pass | 0.0131048569718718 | 13 | Frequency Brier 0.157694869, rule Brier 0.144590012. Evaluation N=189. |
| Second clue erased | pass | 0.0158114336374529 | 28 | Frequency Brier 0.157694869, rule Brier 0.1418834353. Evaluation N=189. |
| Worse erasure for each case | fail | -0.0170268532111985 | 13 | Frequency Brier 0.157694869, rule Brier 0.1747217222. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22366

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [four or more marked directions] and [a neighboring pair 30° apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0017471750332636 | 5 | Frequency Brier 0.05541192435, rule Brier 0.05366474931. Evaluation N=189. |
| First clue erased | pass | 0.000518527473899806 | 5 | Frequency Brier 0.05541192435, rule Brier 0.05489339687. Evaluation N=189. |
| Second clue erased | pass | 0.0107326236324504 | 5 | Frequency Brier 0.05541192435, rule Brier 0.04467930072. Evaluation N=189. |
| Worse erasure for each case | fail | -0.00163883066503014 | 5 | Frequency Brier 0.05541192435, rule Brier 0.05705075501. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22371

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [four or more marked directions] and [a neighboring pair 30° apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0152533922749495 | 5 | Frequency Brier 0.157694869, rule Brier 0.1424414767. Evaluation N=189. |
| First clue erased | pass | 0.0105859303890932 | 5 | Frequency Brier 0.157694869, rule Brier 0.1471089386. Evaluation N=189. |
| Second clue erased | pass | 0.0135756883154042 | 5 | Frequency Brier 0.157694869, rule Brier 0.1441191807. Evaluation N=189. |
| Worse erasure for each case | pass | 0.00241452364568723 | 5 | Frequency Brier 0.157694869, rule Brier 0.1552803453. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22376

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [four or more marked directions] and [an antipodal pair]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0174350441230496 | 7 | Frequency Brier 0.05541192435, rule Brier 0.03797688022. Evaluation N=189. |
| First clue erased | pass | 0.0104118258994107 | 7 | Frequency Brier 0.05541192435, rule Brier 0.04500009845. Evaluation N=189. |
| Second clue erased | pass | 0.0108974739680666 | 7 | Frequency Brier 0.05541192435, rule Brier 0.04451445038. Evaluation N=189. |
| Worse erasure for each case | fail | -0.00844999793630886 | 7 | Frequency Brier 0.05541192435, rule Brier 0.06386192228. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22381

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [four or more marked directions] and [an antipodal pair]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00481081614156606 | 7 | Frequency Brier 0.157694869, rule Brier 0.1528840528. Evaluation N=189. |
| First clue erased | pass | 0.00528347410370719 | 7 | Frequency Brier 0.157694869, rule Brier 0.1524113949. Evaluation N=189. |
| Second clue erased | pass | 0.0122338307855092 | 7 | Frequency Brier 0.157694869, rule Brier 0.1454610382. Evaluation N=189. |
| Worse erasure for each case | fail | -0.0031542383088024 | 7 | Frequency Brier 0.157694869, rule Brier 0.1608491073. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22386

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [four or more marked directions] and [an equally spaced triple]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00906695432467135 | 7 | Frequency Brier 0.05541192435, rule Brier 0.04634497002. Evaluation N=189. |
| First clue erased | pass | 0.00154591783583456 | 7 | Frequency Brier 0.05541192435, rule Brier 0.05386600651. Evaluation N=189. |
| Second clue erased | pass | 0.0108974739680666 | 7 | Frequency Brier 0.05541192435, rule Brier 0.04451445038. Evaluation N=189. |
| Worse erasure for each case | fail | -0.0141326816007034 | 7 | Frequency Brier 0.05541192435, rule Brier 0.06954460595. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22391

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [four or more marked directions] and [an equally spaced triple]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0132901951137335 | 7 | Frequency Brier 0.157694869, rule Brier 0.1444046739. Evaluation N=189. |
| First clue erased | pass | 0.00276923989809622 | 7 | Frequency Brier 0.157694869, rule Brier 0.1549256291. Evaluation N=189. |
| Second clue erased | pass | 0.0122338307855092 | 7 | Frequency Brier 0.157694869, rule Brier 0.1454610382. Evaluation N=189. |
| Worse erasure for each case | fail | -0.00535091129814472 | 7 | Frequency Brier 0.157694869, rule Brier 0.1630457803. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22396

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00592193448228465 | 5 | Frequency Brier 0.05541192435, rule Brier 0.04948998987. Evaluation N=189. |
| First clue erased | pass | 0.00273101031250136 | 5 | Frequency Brier 0.05541192435, rule Brier 0.05268091404. Evaluation N=189. |
| Second clue erased | pass | 0.0107326236324504 | 5 | Frequency Brier 0.05541192435, rule Brier 0.04467930072. Evaluation N=189. |
| Worse erasure for each case | fail | -0.000341547070982787 | 5 | Frequency Brier 0.05541192435, rule Brier 0.05575347142. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22401

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0111902574101269 | 5 | Frequency Brier 0.157694869, rule Brier 0.1465046116. Evaluation N=189. |
| First clue erased | pass | 0.00931760193851117 | 5 | Frequency Brier 0.157694869, rule Brier 0.148377267. Evaluation N=189. |
| Second clue erased | pass | 0.0135756883154042 | 5 | Frequency Brier 0.157694869, rule Brier 0.1441191807. Evaluation N=189. |
| Worse erasure for each case | pass | 0.000805292772983579 | 5 | Frequency Brier 0.157694869, rule Brier 0.1568895762. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22406

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Too little support — Both clues visible, First clue erased, Second clue erased, Worse erasure for each case. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | insufficient | — | 4 | Smallest required support 4. Evaluation N=189. |
| First clue erased | insufficient | — | 4 | Smallest required support 4. Evaluation N=189. |
| Second clue erased | insufficient | — | 4 | Smallest required support 4. Evaluation N=189. |
| Worse erasure for each case | insufficient | — | 4 | Smallest required support 4. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 22411

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Too little support — Both clues visible, First clue erased, Second clue erased, Worse erasure for each case. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | insufficient | — | 4 | Smallest required support 4. Evaluation N=189. |
| First clue erased | insufficient | — | 4 | Smallest required support 4. Evaluation N=189. |
| Second clue erased | insufficient | — | 4 | Smallest required support 4. Evaluation N=189. |
| Worse erasure for each case | insufficient | — | 4 | Smallest required support 4. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 22416

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000130853838105377 | 8 | Frequency Brier 0.05541192435, rule Brier 0.05528107051. Evaluation N=189. |
| First clue erased | pass | 0.000990152327758641 | 8 | Frequency Brier 0.05541192435, rule Brier 0.05442177202. Evaluation N=189. |
| Second clue erased | pass | 0.000424327394872061 | 8 | Frequency Brier 0.05541192435, rule Brier 0.05498759695. Evaluation N=189. |
| Worse erasure for each case | fail | -0.00521660905904184 | 8 | Frequency Brier 0.05541192435, rule Brier 0.06062853341. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22421

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00482448788956877 | 8 | Frequency Brier 0.157694869, rule Brier 0.1528703811. Evaluation N=189. |
| First clue erased | pass | 0.000889862576196332 | 8 | Frequency Brier 0.157694869, rule Brier 0.1568050064. Evaluation N=189. |
| Second clue erased | pass | 0.00366888301355947 | 8 | Frequency Brier 0.157694869, rule Brier 0.154025986. Evaluation N=189. |
| Worse erasure for each case | fail | -0.00147963862540065 | 8 | Frequency Brier 0.157694869, rule Brier 0.1591745076. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22426

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000345417302795713 | 6 | Frequency Brier 0.05541192435, rule Brier 0.05506650704. Evaluation N=189. |
| First clue erased | pass | 0.002756682159294 | 6 | Frequency Brier 0.05541192435, rule Brier 0.05265524219. Evaluation N=189. |
| Second clue erased | pass | 0.000467614103418841 | 6 | Frequency Brier 0.05541192435, rule Brier 0.05494431024. Evaluation N=189. |
| Worse erasure for each case | fail | -0.00348507531913498 | 6 | Frequency Brier 0.05541192435, rule Brier 0.05889699967. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22431

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00608022046459084 | 6 | Frequency Brier 0.157694869, rule Brier 0.1516146485. Evaluation N=189. |
| First clue erased | pass | 0.00881898390202512 | 6 | Frequency Brier 0.157694869, rule Brier 0.1488758851. Evaluation N=189. |
| Second clue erased | pass | 0.0100955373120712 | 6 | Frequency Brier 0.157694869, rule Brier 0.1475993317. Evaluation N=189. |
| Worse erasure for each case | fail | -0.000978499047684295 | 6 | Frequency Brier 0.157694869, rule Brier 0.158673368. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22436

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [an antipodal pair] and [an equally spaced triple]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0158222287799186 | 18 | Frequency Brier 0.05541192435, rule Brier 0.03958969557. Evaluation N=189. |
| First clue erased | pass | 0.00197094150052175 | 18 | Frequency Brier 0.05541192435, rule Brier 0.05344098285. Evaluation N=189. |
| Second clue erased | pass | 0.0126933771932126 | 18 | Frequency Brier 0.05541192435, rule Brier 0.04271854715. Evaluation N=189. |
| Worse erasure for each case | fail | -0.00190273752945013 | 18 | Frequency Brier 0.05541192435, rule Brier 0.05731466188. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22441

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [an antipodal pair] and [an equally spaced triple]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0146893510193755 | 18 | Frequency Brier 0.157694869, rule Brier 0.1430055179. Evaluation N=189. |
| First clue erased | pass | 0.0106956013075827 | 18 | Frequency Brier 0.157694869, rule Brier 0.1469992677. Evaluation N=189. |
| Second clue erased | pass | 0.0153564494348344 | 18 | Frequency Brier 0.157694869, rule Brier 0.1423384195. Evaluation N=189. |
| Worse erasure for each case | fail | -0.0129377971341142 | 18 | Frequency Brier 0.157694869, rule Brier 0.1706326661. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22446

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Too little support — Both clues visible, First clue erased, Second clue erased, Worse erasure for each case. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | insufficient | — | 4 | Smallest required support 4. Evaluation N=189. |
| First clue erased | insufficient | — | 4 | Smallest required support 4. Evaluation N=189. |
| Second clue erased | insufficient | — | 4 | Smallest required support 4. Evaluation N=189. |
| Worse erasure for each case | insufficient | — | 4 | Smallest required support 4. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 22451

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Too little support — Both clues visible, First clue erased, Second clue erased, Worse erasure for each case. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | insufficient | — | 4 | Smallest required support 4. Evaluation N=189. |
| First clue erased | insufficient | — | 4 | Smallest required support 4. Evaluation N=189. |
| Second clue erased | insufficient | — | 4 | Smallest required support 4. Evaluation N=189. |
| Worse erasure for each case | insufficient | — | 4 | Smallest required support 4. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 22456

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00334838750020951 | 11 | Frequency Brier 0.05541192435, rule Brier 0.05206353685. Evaluation N=189. |
| First clue erased | pass | 0.00280043450775436 | 11 | Frequency Brier 0.05541192435, rule Brier 0.05261148984. Evaluation N=189. |
| Second clue erased | pass | 0.00100859390264486 | 11 | Frequency Brier 0.05541192435, rule Brier 0.05440333044. Evaluation N=189. |
| Worse erasure for each case | fail | -0.00293738270996041 | 11 | Frequency Brier 0.05541192435, rule Brier 0.05834930706. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22461

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000503278286948933 | 11 | Frequency Brier 0.157694869, rule Brier 0.1581981473. Evaluation N=189. |
| First clue erased | fail | -0.0004160086246843 | 11 | Frequency Brier 0.157694869, rule Brier 0.1581108776. Evaluation N=189. |
| Second clue erased | fail | -0.000164543935029487 | 11 | Frequency Brier 0.157694869, rule Brier 0.1578594129. Evaluation N=189. |
| Worse erasure for each case | fail | -0.000626488198667147 | 11 | Frequency Brier 0.157694869, rule Brier 0.1583213572. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22466

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00364247014400747 | 8 | Frequency Brier 0.05541192435, rule Brier 0.0517694542. Evaluation N=189. |
| First clue erased | pass | 0.0012477875741226 | 8 | Frequency Brier 0.05541192435, rule Brier 0.05416413677. Evaluation N=189. |
| Second clue erased | pass | 0.00508444749778344 | 8 | Frequency Brier 0.05541192435, rule Brier 0.05032747685. Evaluation N=189. |
| Worse erasure for each case | pass | 2.23596109336782e-06 | 8 | Frequency Brier 0.05541192435, rule Brier 0.05540968839. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22471

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00157257340835351 | 8 | Frequency Brier 0.157694869, rule Brier 0.1561222956. Evaluation N=189. |
| First clue erased | pass | 0.00225296316330714 | 8 | Frequency Brier 0.157694869, rule Brier 0.1554419058. Evaluation N=189. |
| Second clue erased | pass | 0.00171456039681422 | 8 | Frequency Brier 0.157694869, rule Brier 0.1559803086. Evaluation N=189. |
| Worse erasure for each case | pass | 0.000426252490915685 | 8 | Frequency Brier 0.157694869, rule Brier 0.1572686165. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22476

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [four or more marked directions] and [an antipodal pair]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000871904659131499 | 22 | Frequency Brier 0.05541192435, rule Brier 0.05454001969. Evaluation N=189. |
| First clue erased | pass | 0.0024025419223621 | 22 | Frequency Brier 0.05541192435, rule Brier 0.05300938243. Evaluation N=189. |
| Second clue erased | pass | 9.99698333786631e-05 | 8 | Frequency Brier 0.05541192435, rule Brier 0.05531195451. Evaluation N=189. |
| Worse erasure for each case | fail | -0.000133046148183068 | 8 | Frequency Brier 0.05541192435, rule Brier 0.0555449705. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22481

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [four or more marked directions] and [an antipodal pair]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0227499299703459 | 22 | Frequency Brier 0.157694869, rule Brier 0.134944939. Evaluation N=189. |
| First clue erased | pass | 0.0161278274557166 | 22 | Frequency Brier 0.157694869, rule Brier 0.1415670415. Evaluation N=189. |
| Second clue erased | fail | -0.000342126514667723 | 8 | Frequency Brier 0.157694869, rule Brier 0.1580369955. Evaluation N=189. |
| Worse erasure for each case | fail | -0.0239607534056874 | 8 | Frequency Brier 0.157694869, rule Brier 0.1816556224. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22486

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [four or more marked directions] and [an equally spaced triple]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000373618706051709 | 72 | Frequency Brier 0.05541192435, rule Brier 0.05503830564. Evaluation N=189. |
| First clue erased | fail | -0.0022856125237743 | 66 | Frequency Brier 0.05541192435, rule Brier 0.05769753687. Evaluation N=189. |
| Second clue erased | pass | 0.00142170960960616 | 8 | Frequency Brier 0.05541192435, rule Brier 0.05399021474. Evaluation N=189. |
| Worse erasure for each case | fail | -0.0028469029191464 | 8 | Frequency Brier 0.05541192435, rule Brier 0.05825882727. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 22491

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [four or more marked directions] and [an equally spaced triple]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00711676647336507 | 72 | Frequency Brier 0.157694869, rule Brier 0.1505781025. Evaluation N=189. |
| First clue erased | pass | 0.0157583852787982 | 66 | Frequency Brier 0.157694869, rule Brier 0.1419364837. Evaluation N=189. |
| Second clue erased | fail | -0.00474750139008165 | 8 | Frequency Brier 0.157694869, rule Brier 0.1624423704. Evaluation N=189. |
| Worse erasure for each case | fail | -0.0134838955619276 | 8 | Frequency Brier 0.157694869, rule Brier 0.1711787645. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22496

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00184114463264425 | 11 | Frequency Brier 0.05541192435, rule Brier 0.05357077971. Evaluation N=189. |
| First clue erased | pass | 0.00246192861817228 | 11 | Frequency Brier 0.05541192435, rule Brier 0.05294999573. Evaluation N=189. |
| Second clue erased | pass | 0.00366623511650388 | 8 | Frequency Brier 0.05541192435, rule Brier 0.05174568923. Evaluation N=189. |
| Worse erasure for each case | pass | 0.000332218541934479 | 8 | Frequency Brier 0.05541192435, rule Brier 0.05507970581. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22501

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000353723214244428 | 11 | Frequency Brier 0.157694869, rule Brier 0.1580485922. Evaluation N=189. |
| First clue erased | fail | -0.000310031763440771 | 11 | Frequency Brier 0.157694869, rule Brier 0.1580049007. Evaluation N=189. |
| Second clue erased | fail | -0.000197508849963002 | 8 | Frequency Brier 0.157694869, rule Brier 0.1578923778. Evaluation N=189. |
| Worse erasure for each case | fail | -0.000446288737718292 | 8 | Frequency Brier 0.157694869, rule Brier 0.1581411577. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22506

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00517609396403333 | 30 | Frequency Brier 0.05541192435, rule Brier 0.05023583038. Evaluation N=189. |
| First clue erased | pass | 0.00657437299626979 | 28 | Frequency Brier 0.05541192435, rule Brier 0.04883755135. Evaluation N=189. |
| Second clue erased | pass | 0.000837032773232958 | 10 | Frequency Brier 0.05541192435, rule Brier 0.05457489157. Evaluation N=189. |
| Worse erasure for each case | pass | 1.08253073770742e-05 | 10 | Frequency Brier 0.05541192435, rule Brier 0.05540109904. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22511

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0127683395816632 | 30 | Frequency Brier 0.157694869, rule Brier 0.1449265294. Evaluation N=189. |
| First clue erased | pass | 0.0155346023725 | 28 | Frequency Brier 0.157694869, rule Brier 0.1421602666. Evaluation N=189. |
| Second clue erased | pass | 0.00831910353075768 | 10 | Frequency Brier 0.157694869, rule Brier 0.1493757654. Evaluation N=189. |
| Worse erasure for each case | fail | -0.0130483901549062 | 10 | Frequency Brier 0.157694869, rule Brier 0.1707432591. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22516

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000230435576967253 | 72 | Frequency Brier 0.05541192435, rule Brier 0.05518148877. Evaluation N=189. |
| First clue erased | pass | 0.00030921548253824 | 66 | Frequency Brier 0.05541192435, rule Brier 0.05510270886. Evaluation N=189. |
| Second clue erased | pass | 9.67921528232177e-05 | 10 | Frequency Brier 0.05541192435, rule Brier 0.05531513219. Evaluation N=189. |
| Worse erasure for each case | pass | 3.24857777421889e-05 | 10 | Frequency Brier 0.05541192435, rule Brier 0.05537943857. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22521

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00698749000152654 | 72 | Frequency Brier 0.157694869, rule Brier 0.150707379. Evaluation N=189. |
| First clue erased | pass | 0.0198332019891332 | 66 | Frequency Brier 0.157694869, rule Brier 0.137861667. Evaluation N=189. |
| Second clue erased | fail | -0.00534813046071905 | 10 | Frequency Brier 0.157694869, rule Brier 0.1630429994. Evaluation N=189. |
| Worse erasure for each case | fail | -0.0173669001650302 | 10 | Frequency Brier 0.157694869, rule Brier 0.1750617691. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22526

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000240110187369261 | 11 | Frequency Brier 0.05541192435, rule Brier 0.05517181416. Evaluation N=189. |
| First clue erased | pass | 0.000217393360206264 | 11 | Frequency Brier 0.05541192435, rule Brier 0.05519453099. Evaluation N=189. |
| Second clue erased | pass | 0.000170782309158943 | 10 | Frequency Brier 0.05541192435, rule Brier 0.05524114204. Evaluation N=189. |
| Worse erasure for each case | pass | 0.000132684754185639 | 10 | Frequency Brier 0.05541192435, rule Brier 0.05527923959. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22531

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000512311387894926 | 11 | Frequency Brier 0.157694869, rule Brier 0.1582071804. Evaluation N=189. |
| First clue erased | fail | -0.000274782532111217 | 11 | Frequency Brier 0.157694869, rule Brier 0.1579696515. Evaluation N=189. |
| Second clue erased | fail | -0.000202802462839741 | 10 | Frequency Brier 0.157694869, rule Brier 0.1578976714. Evaluation N=189. |
| Worse erasure for each case | fail | -0.00042561616377601 | 10 | Frequency Brier 0.157694869, rule Brier 0.1581204851. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22536

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [an antipodal pair] and [an equally spaced triple]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00249075789939745 | 74 | Frequency Brier 0.05541192435, rule Brier 0.05292116645. Evaluation N=189. |
| First clue erased | fail | -0.00253463952710591 | 66 | Frequency Brier 0.05541192435, rule Brier 0.05794656387. Evaluation N=189. |
| Second clue erased | pass | 0.00155396891570811 | 28 | Frequency Brier 0.05541192435, rule Brier 0.05385795543. Evaluation N=189. |
| Worse erasure for each case | fail | -0.00311117510262016 | 28 | Frequency Brier 0.05541192435, rule Brier 0.05852309945. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 22541

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [an antipodal pair] and [an equally spaced triple]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00224841165460388 | 74 | Frequency Brier 0.157694869, rule Brier 0.1554464573. Evaluation N=189. |
| First clue erased | pass | 0.00386142385716218 | 66 | Frequency Brier 0.157694869, rule Brier 0.1538334451. Evaluation N=189. |
| Second clue erased | fail | -0.000890845886835162 | 28 | Frequency Brier 0.157694869, rule Brier 0.1585857149. Evaluation N=189. |
| Worse erasure for each case | fail | -0.00264844257513377 | 28 | Frequency Brier 0.157694869, rule Brier 0.1603433115. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22546

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** The rule's forecast beat the baseline across all visibility conditions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00316997040541234 | 33 | Frequency Brier 0.05541192435, rule Brier 0.05224195394. Evaluation N=189. |
| First clue erased | pass | 0.00133967339957264 | 13 | Frequency Brier 0.05541192435, rule Brier 0.05407225095. Evaluation N=189. |
| Second clue erased | pass | 0.00580573426110874 | 28 | Frequency Brier 0.05541192435, rule Brier 0.04960619009. Evaluation N=189. |
| Worse erasure for each case | pass | 0.000540132455621636 | 13 | Frequency Brier 0.05541192435, rule Brier 0.05487179189. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22551

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0261323272918552 | 33 | Frequency Brier 0.157694869, rule Brier 0.1315625417. Evaluation N=189. |
| First clue erased | pass | 0.00902622052145799 | 13 | Frequency Brier 0.157694869, rule Brier 0.1486686484. Evaluation N=189. |
| Second clue erased | pass | 0.0142654278220449 | 28 | Frequency Brier 0.157694869, rule Brier 0.1434294411. Evaluation N=189. |
| Worse erasure for each case | fail | -0.0131711022573082 | 13 | Frequency Brier 0.157694869, rule Brier 0.1708659712. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22556

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000218719371127239 | 75 | Frequency Brier 0.05541192435, rule Brier 0.05519320498. Evaluation N=189. |
| First clue erased | pass | 4.01068549892858e-05 | 13 | Frequency Brier 0.05541192435, rule Brier 0.05537181749. Evaluation N=189. |
| Second clue erased | pass | 0.000408421127153585 | 66 | Frequency Brier 0.05541192435, rule Brier 0.05500350322. Evaluation N=189. |
| Worse erasure for each case | fail | -5.89853495347875e-05 | 13 | Frequency Brier 0.05541192435, rule Brier 0.0554709097. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22561

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00640959152145343 | 75 | Frequency Brier 0.157694869, rule Brier 0.1512852774. Evaluation N=189. |
| First clue erased | fail | -0.00664605133868618 | 13 | Frequency Brier 0.157694869, rule Brier 0.1643409203. Evaluation N=189. |
| Second clue erased | pass | 0.0204526438773784 | 66 | Frequency Brier 0.157694869, rule Brier 0.1372422251. Evaluation N=189. |
| Worse erasure for each case | fail | -0.0188886225998774 | 13 | Frequency Brier 0.157694869, rule Brier 0.1765834916. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 22566

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: [four or more marked directions] with [a neighboring pair 30° apart] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000221892051792738 | 5 | Frequency Brier 0.05541192435, rule Brier 0.0556338164. Evaluation N=189. |
| First clue erased | pass | 0.000580274237563995 | 5 | Frequency Brier 0.05541192435, rule Brier 0.05483165011. Evaluation N=189. |
| Second clue erased | pass | 1.629698933623e-05 | 5 | Frequency Brier 0.05541192435, rule Brier 0.05539562736. Evaluation N=189. |
| Worse erasure for each case | fail | -0.000247547540401669 | 5 | Frequency Brier 0.05541192435, rule Brier 0.05565947189. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 22571

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: [four or more marked directions] with [a neighboring pair 30° apart] absent. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00035819833971576 | 5 | Frequency Brier 0.157694869, rule Brier 0.1573366706. Evaluation N=189. |
| First clue erased | pass | 0.00130813768093857 | 5 | Frequency Brier 0.157694869, rule Brier 0.1563867313. Evaluation N=189. |
| Second clue erased | fail | -0.000147048353362406 | 5 | Frequency Brier 0.157694869, rule Brier 0.1578419173. Evaluation N=189. |
| Worse erasure for each case | fail | -0.000767250892528604 | 5 | Frequency Brier 0.157694869, rule Brier 0.1584621199. Evaluation N=189. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).
