# Questions across all future actions · Prediction when a clue goes missing

Every heading opens one four-test series. Score means baseline Brier minus rule Brier.

## Phase 22576

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [first action merging states] and [second action having a fixed point]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000210870974102162 | 750 | Frequency Brier 0.2461694145, rule Brier 0.2463802855. Evaluation N=1674. |
| First clue erased | fail | -0.000191166208054455 | 492 | Frequency Brier 0.2461694145, rule Brier 0.2463605807. Evaluation N=1674. |
| Second clue erased | pass | 8.00831507473676e-05 | 366 | Frequency Brier 0.2461694145, rule Brier 0.2460893313. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00339208553837922 | 366 | Frequency Brier 0.2461694145, rule Brier 0.2495615. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 22581

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [first action merging states] and [second action having a fixed point]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000708986663876171 | 750 | Frequency Brier 0.2009905803, rule Brier 0.2002815936. Evaluation N=1674. |
| First clue erased | pass | 0.000343538325728227 | 492 | Frequency Brier 0.2009905803, rule Brier 0.2006470419. Evaluation N=1674. |
| Second clue erased | pass | 0.000415957188278387 | 366 | Frequency Brier 0.2009905803, rule Brier 0.2005746231. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00953195239824578 | 366 | Frequency Brier 0.2009905803, rule Brier 0.2105225327. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22586

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [first action merging states] and [the two actions commuting]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000703488439734973 | 226 | Frequency Brier 0.2461694145, rule Brier 0.2468729029. Evaluation N=1674. |
| First clue erased | fail | -0.000268109151421531 | 226 | Frequency Brier 0.2461694145, rule Brier 0.2464375237. Evaluation N=1674. |
| Second clue erased | fail | -7.97230108066649e-05 | 226 | Frequency Brier 0.2461694145, rule Brier 0.2462491375. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00518113066114179 | 226 | Frequency Brier 0.2461694145, rule Brier 0.2513505452. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22591

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [first action merging states] and [the two actions commuting]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000923426467994287 | 226 | Frequency Brier 0.2009905803, rule Brier 0.2000671538. Evaluation N=1674. |
| First clue erased | pass | 0.00301067264477858 | 226 | Frequency Brier 0.2009905803, rule Brier 0.1979799076. Evaluation N=1674. |
| Second clue erased | pass | 0.000359176582888421 | 226 | Frequency Brier 0.2009905803, rule Brier 0.2006314037. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0124038586316768 | 226 | Frequency Brier 0.2009905803, rule Brier 0.2133944389. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22596

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [first action merging states] and [at least one state permitting either reply]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0205690685968478 | 758 | Frequency Brier 0.2461694145, rule Brier 0.2256003459. Evaluation N=1674. |
| First clue erased | pass | 0.0303050939193634 | 507 | Frequency Brier 0.2461694145, rule Brier 0.2158643206. Evaluation N=1674. |
| Second clue erased | fail | -0.00744600786547317 | 366 | Frequency Brier 0.2461694145, rule Brier 0.2536154224. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0309772662562275 | 366 | Frequency Brier 0.2461694145, rule Brier 0.2771466808. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22601

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [first action merging states] and [at least one state permitting either reply]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0151653784513976 | 758 | Frequency Brier 0.2009905803, rule Brier 0.1858252018. Evaluation N=1674. |
| First clue erased | pass | 0.0186561737167963 | 507 | Frequency Brier 0.2009905803, rule Brier 0.1823344066. Evaluation N=1674. |
| Second clue erased | fail | -0.00197597986242118 | 366 | Frequency Brier 0.2009905803, rule Brier 0.2029665601. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0257450267085785 | 366 | Frequency Brier 0.2009905803, rule Brier 0.226735607. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22606

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [first action merging states] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.16101185807431 | 572 | Frequency Brier 0.2461694145, rule Brier 0.08515755642. Evaluation N=1674. |
| First clue erased | pass | 0.218029314810085 | 572 | Frequency Brier 0.2461694145, rule Brier 0.02814009969. Evaluation N=1674. |
| Second clue erased | fail | -0.0227019113134128 | 366 | Frequency Brier 0.2461694145, rule Brier 0.2688713258. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0227019113134128 | 366 | Frequency Brier 0.2461694145, rule Brier 0.2688713258. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22611

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [first action merging states] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0533194116126484 | 572 | Frequency Brier 0.2009905803, rule Brier 0.1476711687. Evaluation N=1674. |
| First clue erased | pass | 0.0823877300703607 | 572 | Frequency Brier 0.2009905803, rule Brier 0.1186028502. Evaluation N=1674. |
| Second clue erased | fail | -0.0118420767822946 | 366 | Frequency Brier 0.2009905803, rule Brier 0.2128326571. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0355409991591409 | 366 | Frequency Brier 0.2009905803, rule Brier 0.2365315794. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22616

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [second action having a fixed point] and [the two actions commuting]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000633960941586215 | 292 | Frequency Brier 0.2461694145, rule Brier 0.2468033754. Evaluation N=1674. |
| First clue erased | fail | -0.000473076913890896 | 292 | Frequency Brier 0.2461694145, rule Brier 0.2466424914. Evaluation N=1674. |
| Second clue erased | pass | 7.68833141404357e-05 | 292 | Frequency Brier 0.2461694145, rule Brier 0.2460925312. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00694632885473434 | 292 | Frequency Brier 0.2461694145, rule Brier 0.2531157434. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 22621

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [second action having a fixed point] and [the two actions commuting]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00167021476090368 | 292 | Frequency Brier 0.2009905803, rule Brier 0.1993203655. Evaluation N=1674. |
| First clue erased | pass | 0.00310383158831012 | 292 | Frequency Brier 0.2009905803, rule Brier 0.1978867487. Evaluation N=1674. |
| Second clue erased | pass | 0.000374588598044373 | 292 | Frequency Brier 0.2009905803, rule Brier 0.2006159917. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0138844780121439 | 292 | Frequency Brier 0.2009905803, rule Brier 0.2148750583. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22626

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [second action having a fixed point] and [at least one state permitting either reply]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0195484685494757 | 806 | Frequency Brier 0.2461694145, rule Brier 0.2266209459. Evaluation N=1674. |
| First clue erased | pass | 0.0250268136578601 | 507 | Frequency Brier 0.2461694145, rule Brier 0.2211426008. Evaluation N=1674. |
| Second clue erased | fail | -0.00365688893588101 | 492 | Frequency Brier 0.2461694145, rule Brier 0.2498263034. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0221938975134335 | 492 | Frequency Brier 0.2461694145, rule Brier 0.268363312. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22631

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [second action having a fixed point] and [at least one state permitting either reply]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0127247314071583 | 806 | Frequency Brier 0.2009905803, rule Brier 0.1882658489. Evaluation N=1674. |
| First clue erased | pass | 0.015105690538909 | 507 | Frequency Brier 0.2009905803, rule Brier 0.1858848897. Evaluation N=1674. |
| Second clue erased | fail | -0.00129703428486663 | 492 | Frequency Brier 0.2009905803, rule Brier 0.2022876146. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0181748399837915 | 492 | Frequency Brier 0.2009905803, rule Brier 0.2191654203. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22636

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [second action having a fixed point] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.139647170451116 | 522 | Frequency Brier 0.2461694145, rule Brier 0.106522244. Evaluation N=1674. |
| First clue erased | pass | 0.202194510802322 | 522 | Frequency Brier 0.2461694145, rule Brier 0.0439749037. Evaluation N=1674. |
| Second clue erased | fail | -0.0304677256967614 | 492 | Frequency Brier 0.2461694145, rule Brier 0.2766371402. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0304677256967613 | 492 | Frequency Brier 0.2461694145, rule Brier 0.2766371402. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22641

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [second action having a fixed point] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0504320257668867 | 522 | Frequency Brier 0.2009905803, rule Brier 0.1505585545. Evaluation N=1674. |
| First clue erased | pass | 0.0786310636532156 | 522 | Frequency Brier 0.2009905803, rule Brier 0.1223595166. Evaluation N=1674. |
| Second clue erased | fail | -0.0135704982517099 | 492 | Frequency Brier 0.2009905803, rule Brier 0.2145610785. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0349399317393927 | 492 | Frequency Brier 0.2009905803, rule Brier 0.235930512. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22646

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [the two actions commuting] and [at least one state permitting either reply]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00237294293802859 | 241 | Frequency Brier 0.2461694145, rule Brier 0.2437964716. Evaluation N=1674. |
| First clue erased | pass | 0.00702415942274812 | 241 | Frequency Brier 0.2461694145, rule Brier 0.2391452551. Evaluation N=1674. |
| Second clue erased | fail | -0.00314038054074708 | 241 | Frequency Brier 0.2461694145, rule Brier 0.249309795. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.018753999383676 | 241 | Frequency Brier 0.2461694145, rule Brier 0.2649234139. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22651

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [the two actions commuting] and [at least one state permitting either reply]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00458274874377917 | 241 | Frequency Brier 0.2009905803, rule Brier 0.1964078315. Evaluation N=1674. |
| First clue erased | pass | 0.00513635460623738 | 241 | Frequency Brier 0.2009905803, rule Brier 0.1958542257. Evaluation N=1674. |
| Second clue erased | pass | 0.00309508925989332 | 241 | Frequency Brier 0.2009905803, rule Brier 0.197895491. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0112669324117202 | 241 | Frequency Brier 0.2009905803, rule Brier 0.2122575127. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22656

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [the two actions commuting] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0314837414319603 | 139 | Frequency Brier 0.2461694145, rule Brier 0.2146856731. Evaluation N=1674. |
| First clue erased | pass | 0.0531074755803846 | 139 | Frequency Brier 0.2461694145, rule Brier 0.1930619389. Evaluation N=1674. |
| Second clue erased | fail | -0.00872110439777712 | 139 | Frequency Brier 0.2461694145, rule Brier 0.2548905189. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0188130580148557 | 139 | Frequency Brier 0.2461694145, rule Brier 0.2649824725. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22661

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [the two actions commuting] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000457370402517893 | 139 | Frequency Brier 0.2009905803, rule Brier 0.2005332099. Evaluation N=1674. |
| First clue erased | pass | 0.0103770007836353 | 139 | Frequency Brier 0.2009905803, rule Brier 0.1906135795. Evaluation N=1674. |
| Second clue erased | fail | -0.00411754848300266 | 139 | Frequency Brier 0.2009905803, rule Brier 0.2051081288. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00792206820959424 | 139 | Frequency Brier 0.2009905803, rule Brier 0.2089126485. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22666

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [at least one state permitting either reply] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0862931035127796 | 370 | Frequency Brier 0.2461694145, rule Brier 0.159876311. Evaluation N=1674. |
| First clue erased | pass | 0.145541863464509 | 370 | Frequency Brier 0.2461694145, rule Brier 0.100627551. Evaluation N=1674. |
| Second clue erased | fail | -0.0550242084244368 | 370 | Frequency Brier 0.2461694145, rule Brier 0.3011936229. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0550242084244368 | 370 | Frequency Brier 0.2461694145, rule Brier 0.3011936229. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22671

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [at least one state permitting either reply] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0270945410298308 | 370 | Frequency Brier 0.2009905803, rule Brier 0.1738960392. Evaluation N=1674. |
| First clue erased | pass | 0.0550165304261003 | 370 | Frequency Brier 0.2009905803, rule Brier 0.1459740498. Evaluation N=1674. |
| Second clue erased | fail | -0.0225714829057628 | 370 | Frequency Brier 0.2009905803, rule Brier 0.2235620632. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0366096407397599 | 370 | Frequency Brier 0.2009905803, rule Brier 0.237600221. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22676

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [first action merging states] and [second action having a fixed point]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000130182349893981 | 108 | Frequency Brier 0.2461694145, rule Brier 0.2462995968. Evaluation N=1674. |
| First clue erased | pass | 3.59288550297598e-05 | 108 | Frequency Brier 0.2461694145, rule Brier 0.2461334856. Evaluation N=1674. |
| Second clue erased | fail | -5.93361389865377e-05 | 108 | Frequency Brier 0.2461694145, rule Brier 0.2462287506. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00111314101664334 | 108 | Frequency Brier 0.2461694145, rule Brier 0.2472825555. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 22681

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [first action merging states] and [second action having a fixed point]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 5.93812343277766e-05 | 108 | Frequency Brier 0.2009905803, rule Brier 0.200931199. Evaluation N=1674. |
| First clue erased | pass | 0.000302901721071724 | 108 | Frequency Brier 0.2009905803, rule Brier 0.2006876785. Evaluation N=1674. |
| Second clue erased | pass | 0.000370867032321309 | 108 | Frequency Brier 0.2009905803, rule Brier 0.2006197132. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00440554189374262 | 108 | Frequency Brier 0.2009905803, rule Brier 0.2053961222. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22686

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [first action merging states] and [the two actions commuting]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000103444075264247 | 248 | Frequency Brier 0.2461694145, rule Brier 0.2462728586. Evaluation N=1674. |
| First clue erased | fail | -1.63774980984632e-05 | 248 | Frequency Brier 0.2461694145, rule Brier 0.246185792. Evaluation N=1674. |
| Second clue erased | fail | -0.000140075269391415 | 248 | Frequency Brier 0.2461694145, rule Brier 0.2463094898. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00243522960301459 | 248 | Frequency Brier 0.2461694145, rule Brier 0.2486046441. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22691

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [first action merging states] and [the two actions commuting]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00220730936866526 | 248 | Frequency Brier 0.2009905803, rule Brier 0.1987832709. Evaluation N=1674. |
| First clue erased | pass | 0.00110332786582454 | 248 | Frequency Brier 0.2009905803, rule Brier 0.1998872524. Evaluation N=1674. |
| Second clue erased | fail | -3.30901082222501e-05 | 248 | Frequency Brier 0.2009905803, rule Brier 0.2010236704. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0143062893754966 | 248 | Frequency Brier 0.2009905803, rule Brier 0.2152968696. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22696

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [first action merging states] and [at least one state permitting either reply]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0058428636594445 | 115 | Frequency Brier 0.2461694145, rule Brier 0.2403265508. Evaluation N=1674. |
| First clue erased | pass | 0.0119520516557736 | 115 | Frequency Brier 0.2461694145, rule Brier 0.2342173628. Evaluation N=1674. |
| Second clue erased | fail | -0.00235194069244418 | 115 | Frequency Brier 0.2461694145, rule Brier 0.2485213552. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0115581882928192 | 115 | Frequency Brier 0.2461694145, rule Brier 0.2577276028. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22701

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [first action merging states] and [at least one state permitting either reply]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00405417051616816 | 115 | Frequency Brier 0.2009905803, rule Brier 0.1969364098. Evaluation N=1674. |
| First clue erased | pass | 0.00963070026976925 | 115 | Frequency Brier 0.2009905803, rule Brier 0.19135988. Evaluation N=1674. |
| Second clue erased | fail | -0.000226450716919568 | 115 | Frequency Brier 0.2009905803, rule Brier 0.201217031. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0123155055122175 | 115 | Frequency Brier 0.2009905803, rule Brier 0.2133060858. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22706

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [first action merging states] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.030716318149904 | 204 | Frequency Brier 0.2461694145, rule Brier 0.2154530963. Evaluation N=1674. |
| First clue erased | pass | 0.0517485488795728 | 204 | Frequency Brier 0.2461694145, rule Brier 0.1944208656. Evaluation N=1674. |
| Second clue erased | fail | -0.011996350373305 | 204 | Frequency Brier 0.2461694145, rule Brier 0.2581657649. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0264467735160259 | 204 | Frequency Brier 0.2461694145, rule Brier 0.272616188. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22711

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [first action merging states] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0124775228107059 | 204 | Frequency Brier 0.2009905803, rule Brier 0.1885130575. Evaluation N=1674. |
| First clue erased | pass | 0.0213498509525804 | 204 | Frequency Brier 0.2009905803, rule Brier 0.1796407293. Evaluation N=1674. |
| Second clue erased | fail | -0.00922412895974437 | 204 | Frequency Brier 0.2009905803, rule Brier 0.2102147092. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0175290003931461 | 204 | Frequency Brier 0.2009905803, rule Brier 0.2185195807. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22716

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [second action having a fixed point] and [the two actions commuting]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000201486657427419 | 440 | Frequency Brier 0.2461694145, rule Brier 0.2463709012. Evaluation N=1674. |
| First clue erased | pass | 1.48218967796487e-05 | 344 | Frequency Brier 0.2461694145, rule Brier 0.2461545926. Evaluation N=1674. |
| Second clue erased | fail | -0.000159386818069041 | 440 | Frequency Brier 0.2461694145, rule Brier 0.2463288013. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0027885026395259 | 344 | Frequency Brier 0.2461694145, rule Brier 0.2489579171. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 22721

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [second action having a fixed point] and [the two actions commuting]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000751846183086102 | 440 | Frequency Brier 0.2009905803, rule Brier 0.2002387341. Evaluation N=1674. |
| First clue erased | pass | 0.000449182749964416 | 344 | Frequency Brier 0.2009905803, rule Brier 0.2005413975. Evaluation N=1674. |
| Second clue erased | pass | 0.000331327373449014 | 440 | Frequency Brier 0.2009905803, rule Brier 0.2006592529. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00421830053276231 | 344 | Frequency Brier 0.2009905803, rule Brier 0.2052088808. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22726

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [second action having a fixed point] and [at least one state permitting either reply]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00989608094169281 | 149 | Frequency Brier 0.2461694145, rule Brier 0.2362733336. Evaluation N=1674. |
| First clue erased | pass | 0.014937508366569 | 149 | Frequency Brier 0.2461694145, rule Brier 0.2312319061. Evaluation N=1674. |
| Second clue erased | fail | -0.00085434060090489 | 149 | Frequency Brier 0.2461694145, rule Brier 0.2470237551. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.011196127924229 | 149 | Frequency Brier 0.2461694145, rule Brier 0.2573655424. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22731

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [second action having a fixed point] and [at least one state permitting either reply]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0060059734361953 | 149 | Frequency Brier 0.2009905803, rule Brier 0.1949846068. Evaluation N=1674. |
| First clue erased | pass | 0.00987574126735694 | 149 | Frequency Brier 0.2009905803, rule Brier 0.191114839. Evaluation N=1674. |
| Second clue erased | pass | 5.90473361729293e-05 | 149 | Frequency Brier 0.2009905803, rule Brier 0.2009315329. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0100700660399923 | 149 | Frequency Brier 0.2009905803, rule Brier 0.2110606463. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22736

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.036112923805717 | 280 | Frequency Brier 0.2461694145, rule Brier 0.2100564907. Evaluation N=1674. |
| First clue erased | pass | 0.0730684317110196 | 280 | Frequency Brier 0.2461694145, rule Brier 0.1731009828. Evaluation N=1674. |
| Second clue erased | fail | -0.0214903148045877 | 280 | Frequency Brier 0.2461694145, rule Brier 0.2676597293. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.035006217766972 | 280 | Frequency Brier 0.2461694145, rule Brier 0.2811756323. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22741

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0145178272007546 | 280 | Frequency Brier 0.2009905803, rule Brier 0.1864727531. Evaluation N=1674. |
| First clue erased | pass | 0.0301508834893257 | 280 | Frequency Brier 0.2009905803, rule Brier 0.1708396968. Evaluation N=1674. |
| Second clue erased | fail | -0.0114691550463593 | 280 | Frequency Brier 0.2009905803, rule Brier 0.2124597353. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0213021330860731 | 280 | Frequency Brier 0.2009905803, rule Brier 0.2222927134. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22746

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [the two actions commuting] and [at least one state permitting either reply]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0325369571215229 | 404 | Frequency Brier 0.2461694145, rule Brier 0.2136324574. Evaluation N=1674. |
| First clue erased | pass | 0.0386749034297565 | 404 | Frequency Brier 0.2461694145, rule Brier 0.2074945111. Evaluation N=1674. |
| Second clue erased | fail | -0.00260175539095947 | 344 | Frequency Brier 0.2461694145, rule Brier 0.2487711699. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.041770190827209 | 344 | Frequency Brier 0.2461694145, rule Brier 0.2879396053. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22751

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [the two actions commuting] and [at least one state permitting either reply]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.026505282025321 | 404 | Frequency Brier 0.2009905803, rule Brier 0.1744852982. Evaluation N=1674. |
| First clue erased | pass | 0.022600098163082 | 404 | Frequency Brier 0.2009905803, rule Brier 0.1783904821. Evaluation N=1674. |
| Second clue erased | pass | 0.00290642708158342 | 344 | Frequency Brier 0.2009905803, rule Brier 0.1980841532. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0348174747346439 | 344 | Frequency Brier 0.2009905803, rule Brier 0.235808055. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22756

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [the two actions commuting] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.156672348551206 | 717 | Frequency Brier 0.2461694145, rule Brier 0.08949706595. Evaluation N=1674. |
| First clue erased | pass | 0.208168904186556 | 717 | Frequency Brier 0.2461694145, rule Brier 0.03800051031. Evaluation N=1674. |
| Second clue erased | fail | -0.0278524008875765 | 344 | Frequency Brier 0.2461694145, rule Brier 0.2740218154. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0278524008875766 | 344 | Frequency Brier 0.2461694145, rule Brier 0.2740218154. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22761

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [the two actions commuting] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0634599917426016 | 717 | Frequency Brier 0.2009905803, rule Brier 0.1375305885. Evaluation N=1674. |
| First clue erased | pass | 0.0852913904061348 | 717 | Frequency Brier 0.2009905803, rule Brier 0.1156991899. Evaluation N=1674. |
| Second clue erased | fail | -0.024965079805881 | 344 | Frequency Brier 0.2009905803, rule Brier 0.2259556601. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0460956950618285 | 344 | Frequency Brier 0.2009905803, rule Brier 0.2470862753. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22766

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0139629606025925 | 143 | Frequency Brier 0.2461694145, rule Brier 0.2322064539. Evaluation N=1674. |
| First clue erased | pass | 0.0354036428305716 | 143 | Frequency Brier 0.2461694145, rule Brier 0.2107657717. Evaluation N=1674. |
| Second clue erased | fail | -0.0297951621164296 | 143 | Frequency Brier 0.2461694145, rule Brier 0.2759645766. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0329865982900628 | 143 | Frequency Brier 0.2461694145, rule Brier 0.2791560128. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22771

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00554997730218143 | 143 | Frequency Brier 0.2009905803, rule Brier 0.195440603. Evaluation N=1674. |
| First clue erased | pass | 0.0145935394089615 | 143 | Frequency Brier 0.2009905803, rule Brier 0.1863970409. Evaluation N=1674. |
| Second clue erased | fail | -0.0139518840451587 | 143 | Frequency Brier 0.2009905803, rule Brier 0.2149424643. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.018768856315121 | 143 | Frequency Brier 0.2009905803, rule Brier 0.2197594366. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22776

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [first action merging states] and [second action having a fixed point]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000436356469639992 | 642 | Frequency Brier 0.2461694145, rule Brier 0.246605771. Evaluation N=1674. |
| First clue erased | fail | -0.000176369375210705 | 492 | Frequency Brier 0.2461694145, rule Brier 0.2463457839. Evaluation N=1674. |
| Second clue erased | pass | 6.74829916793296e-05 | 366 | Frequency Brier 0.2461694145, rule Brier 0.2461019315. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00317242870856252 | 366 | Frequency Brier 0.2461694145, rule Brier 0.2493418432. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 22781

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [first action merging states] and [second action having a fixed point]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000425283029676676 | 642 | Frequency Brier 0.2009905803, rule Brier 0.2005652972. Evaluation N=1674. |
| First clue erased | pass | 0.000322918695000229 | 492 | Frequency Brier 0.2009905803, rule Brier 0.2006676616. Evaluation N=1674. |
| Second clue erased | pass | 0.000267793273463018 | 366 | Frequency Brier 0.2009905803, rule Brier 0.200722787. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00436377344674482 | 366 | Frequency Brier 0.2009905803, rule Brier 0.2053543537. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22786

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [first action merging states] and [the two actions commuting]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000153614751274816 | 474 | Frequency Brier 0.2461694145, rule Brier 0.2463230293. Evaluation N=1674. |
| First clue erased | fail | -3.48163685604808e-05 | 344 | Frequency Brier 0.2461694145, rule Brier 0.2462042309. Evaluation N=1674. |
| Second clue erased | pass | 5.09964919122308e-05 | 366 | Frequency Brier 0.2461694145, rule Brier 0.246118418. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00119043684877773 | 344 | Frequency Brier 0.2461694145, rule Brier 0.2473598513. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 22791

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [first action merging states] and [the two actions commuting]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000138888506125784 | 474 | Frequency Brier 0.2009905803, rule Brier 0.2011294688. Evaluation N=1674. |
| First clue erased | pass | 0.000224042714046191 | 344 | Frequency Brier 0.2009905803, rule Brier 0.2007665376. Evaluation N=1674. |
| Second clue erased | fail | -0.000104842507071351 | 366 | Frequency Brier 0.2009905803, rule Brier 0.2010954228. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.000676447606299702 | 344 | Frequency Brier 0.2009905803, rule Brier 0.2016670279. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 22796

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [first action merging states] and [at least one state permitting either reply]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0112676292978244 | 643 | Frequency Brier 0.2461694145, rule Brier 0.2349017852. Evaluation N=1674. |
| First clue erased | pass | 0.0178862962778279 | 507 | Frequency Brier 0.2461694145, rule Brier 0.2282831182. Evaluation N=1674. |
| Second clue erased | fail | -0.00155903267940016 | 366 | Frequency Brier 0.2461694145, rule Brier 0.2477284472. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0139073885809777 | 366 | Frequency Brier 0.2461694145, rule Brier 0.2600768031. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22801

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [first action merging states] and [at least one state permitting either reply]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00794112128513266 | 643 | Frequency Brier 0.2009905803, rule Brier 0.193049459. Evaluation N=1674. |
| First clue erased | pass | 0.0102627596036032 | 507 | Frequency Brier 0.2009905803, rule Brier 0.1907278207. Evaluation N=1674. |
| Second clue erased | pass | 0.000400644151304252 | 366 | Frequency Brier 0.2009905803, rule Brier 0.2005899361. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0100844854647876 | 366 | Frequency Brier 0.2009905803, rule Brier 0.2110750657. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22806

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [first action merging states] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0666949832346681 | 776 | Frequency Brier 0.2461694145, rule Brier 0.1794744313. Evaluation N=1674. |
| First clue erased | pass | 0.128367493319758 | 734 | Frequency Brier 0.2461694145, rule Brier 0.1178019212. Evaluation N=1674. |
| Second clue erased | fail | -0.00123730431348232 | 366 | Frequency Brier 0.2461694145, rule Brier 0.2474067188. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00123730431348232 | 366 | Frequency Brier 0.2461694145, rule Brier 0.2474067188. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22811

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [first action merging states] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0200017130949689 | 776 | Frequency Brier 0.2009905803, rule Brier 0.1809888672. Evaluation N=1674. |
| First clue erased | pass | 0.044307555700798 | 734 | Frequency Brier 0.2009905803, rule Brier 0.1566830246. Evaluation N=1674. |
| Second clue erased | pass | 0.000376790718074199 | 366 | Frequency Brier 0.2009905803, rule Brier 0.2006137896. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00941838131311562 | 366 | Frequency Brier 0.2009905803, rule Brier 0.2104089616. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22816

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [second action having a fixed point] and [the two actions commuting]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00109759452218289 | 732 | Frequency Brier 0.2461694145, rule Brier 0.247267009. Evaluation N=1674. |
| First clue erased | fail | -0.000160868548118726 | 344 | Frequency Brier 0.2461694145, rule Brier 0.246330283. Evaluation N=1674. |
| Second clue erased | fail | -0.000393531008295034 | 492 | Frequency Brier 0.2461694145, rule Brier 0.2465629455. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00635721650715071 | 344 | Frequency Brier 0.2461694145, rule Brier 0.252526631. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22821

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [second action having a fixed point] and [the two actions commuting]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00100171608445757 | 732 | Frequency Brier 0.2009905803, rule Brier 0.2019922964. Evaluation N=1674. |
| First clue erased | pass | 0.00138620808139334 | 344 | Frequency Brier 0.2009905803, rule Brier 0.1996043722. Evaluation N=1674. |
| Second clue erased | fail | -0.00119834081342307 | 492 | Frequency Brier 0.2009905803, rule Brier 0.2021889211. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00791907387760526 | 344 | Frequency Brier 0.2009905803, rule Brier 0.2089096541. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 22826

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0071900390980365 | 701 | Frequency Brier 0.2461694145, rule Brier 0.2389793754. Evaluation N=1674. |
| First clue erased | pass | 0.00966375635497033 | 507 | Frequency Brier 0.2461694145, rule Brier 0.2365056581. Evaluation N=1674. |
| Second clue erased | fail | -9.79309817212282e-05 | 492 | Frequency Brier 0.2461694145, rule Brier 0.2462673455. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00643150477331395 | 492 | Frequency Brier 0.2461694145, rule Brier 0.2526009193. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22831

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00478765347637566 | 701 | Frequency Brier 0.2009905803, rule Brier 0.1962029268. Evaluation N=1674. |
| First clue erased | pass | 0.00563040351543428 | 507 | Frequency Brier 0.2009905803, rule Brier 0.1953601768. Evaluation N=1674. |
| Second clue erased | pass | 0.000377580407305511 | 492 | Frequency Brier 0.2009905803, rule Brier 0.2006129999. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00490181142647644 | 492 | Frequency Brier 0.2009905803, rule Brier 0.2058923917. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22836

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0423777753512667 | 802 | Frequency Brier 0.2461694145, rule Brier 0.2037916391. Evaluation N=1674. |
| First clue erased | pass | 0.074068152385228 | 734 | Frequency Brier 0.2461694145, rule Brier 0.1721012621. Evaluation N=1674. |
| Second clue erased | fail | -6.48704842227954e-05 | 492 | Frequency Brier 0.2461694145, rule Brier 0.246234285. Evaluation N=1674. |
| Worse erasure for each case | fail | -6.48704842227954e-05 | 492 | Frequency Brier 0.2461694145, rule Brier 0.246234285. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22841

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0141142292351639 | 802 | Frequency Brier 0.2009905803, rule Brier 0.186876351. Evaluation N=1674. |
| First clue erased | pass | 0.0264583315140177 | 734 | Frequency Brier 0.2009905803, rule Brier 0.1745322488. Evaluation N=1674. |
| Second clue erased | pass | 0.000325248059266425 | 492 | Frequency Brier 0.2009905803, rule Brier 0.2006653322. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00481970843511773 | 492 | Frequency Brier 0.2009905803, rule Brier 0.2058102887. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22846

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [the two actions commuting] and [at least one state permitting either reply]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.014170364369584 | 645 | Frequency Brier 0.2461694145, rule Brier 0.2319990501. Evaluation N=1674. |
| First clue erased | pass | 0.0192231756539775 | 507 | Frequency Brier 0.2461694145, rule Brier 0.2269462388. Evaluation N=1674. |
| Second clue erased | fail | -0.000664526612029814 | 344 | Frequency Brier 0.2461694145, rule Brier 0.2468339411. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0139940847157692 | 344 | Frequency Brier 0.2461694145, rule Brier 0.2601634992. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22851

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [the two actions commuting] and [at least one state permitting either reply]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00867524918201656 | 645 | Frequency Brier 0.2009905803, rule Brier 0.1923153311. Evaluation N=1674. |
| First clue erased | pass | 0.0114330206191222 | 507 | Frequency Brier 0.2009905803, rule Brier 0.1895575596. Evaluation N=1674. |
| Second clue erased | fail | -0.00351164112711316 | 344 | Frequency Brier 0.2009905803, rule Brier 0.2045022214. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0130316009030953 | 344 | Frequency Brier 0.2009905803, rule Brier 0.2140221812. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22856

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0856877919559552 | 800 | Frequency Brier 0.2461694145, rule Brier 0.1604816225. Evaluation N=1674. |
| First clue erased | pass | 0.139456407957233 | 734 | Frequency Brier 0.2461694145, rule Brier 0.1067130065. Evaluation N=1674. |
| Second clue erased | fail | -0.000794664577568355 | 344 | Frequency Brier 0.2461694145, rule Brier 0.2469640791. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.000794664577568355 | 344 | Frequency Brier 0.2461694145, rule Brier 0.2469640791. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22861

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0545606100476302 | 800 | Frequency Brier 0.2009905803, rule Brier 0.1464299702. Evaluation N=1674. |
| First clue erased | pass | 0.0650463284450348 | 734 | Frequency Brier 0.2009905803, rule Brier 0.1359442518. Evaluation N=1674. |
| Second clue erased | fail | -0.00349382800288006 | 344 | Frequency Brier 0.2009905803, rule Brier 0.2044844083. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.0192726600463962 | 344 | Frequency Brier 0.2009905803, rule Brier 0.2202632403. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22866

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0399402482280072 | 513 | Frequency Brier 0.2461694145, rule Brier 0.2062291663. Evaluation N=1674. |
| First clue erased | pass | 0.0642566705468491 | 513 | Frequency Brier 0.2461694145, rule Brier 0.181912744. Evaluation N=1674. |
| Second clue erased | fail | -0.00312584680983827 | 507 | Frequency Brier 0.2461694145, rule Brier 0.2492952613. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00312584680983827 | 507 | Frequency Brier 0.2461694145, rule Brier 0.2492952613. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22871

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0115861361215617 | 513 | Frequency Brier 0.2009905803, rule Brier 0.1894044441. Evaluation N=1674. |
| First clue erased | pass | 0.0228499233149441 | 513 | Frequency Brier 0.2009905803, rule Brier 0.178140657. Evaluation N=1674. |
| Second clue erased | fail | -0.00126384899871945 | 507 | Frequency Brier 0.2009905803, rule Brier 0.2022544293. Evaluation N=1674. |
| Worse erasure for each case | fail | -0.00566818894218432 | 507 | Frequency Brier 0.2009905803, rule Brier 0.2066587692. Evaluation N=1674. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).
