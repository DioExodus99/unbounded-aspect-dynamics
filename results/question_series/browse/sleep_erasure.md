# Reports after awakening · Prediction when a clue goes missing

Every heading opens one four-test series. Score means baseline Brier minus rule Brier.

## Phase 21376

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000434143921473604 | 19 | Frequency Brier 0.07593683244, rule Brier 0.07550268852. Evaluation N=133. |
| First clue erased | pass | 8.91774108929544e-05 | 19 | Frequency Brier 0.07593683244, rule Brier 0.07584765503. Evaluation N=133. |
| Second clue erased | fail | -7.10685928757837e-05 | 19 | Frequency Brier 0.07593683244, rule Brier 0.07600790103. Evaluation N=133. |
| Worse erasure for each case | fail | -0.000849589011357135 | 19 | Frequency Brier 0.07593683244, rule Brier 0.07678642145. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21381

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000823592757842287 | 19 | Frequency Brier 0.05653397309, rule Brier 0.05571038034. Evaluation N=133. |
| First clue erased | pass | 0.000138998858943119 | 19 | Frequency Brier 0.05653397309, rule Brier 0.05639497423. Evaluation N=133. |
| Second clue erased | fail | -3.77181783995373e-05 | 19 | Frequency Brier 0.05653397309, rule Brier 0.05657169127. Evaluation N=133. |
| Worse erasure for each case | fail | -0.0011171236658807 | 19 | Frequency Brier 0.05653397309, rule Brier 0.05765109676. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21386

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00217085173695475 | 62 | Frequency Brier 0.07593683244, rule Brier 0.07810768418. Evaluation N=133. |
| First clue erased | fail | -0.000971692641337479 | 62 | Frequency Brier 0.07593683244, rule Brier 0.07690852508. Evaluation N=133. |
| Second clue erased | fail | -0.000232581516371608 | 62 | Frequency Brier 0.07593683244, rule Brier 0.07616941396. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00255624681615853 | 62 | Frequency Brier 0.07593683244, rule Brier 0.07849307926. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21391

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.0022800034229781 | 62 | Frequency Brier 0.05653397309, rule Brier 0.05881397652. Evaluation N=133. |
| First clue erased | fail | -0.00093028062275996 | 62 | Frequency Brier 0.05653397309, rule Brier 0.05746425372. Evaluation N=133. |
| Second clue erased | fail | -0.000222007482519951 | 62 | Frequency Brier 0.05653397309, rule Brier 0.05675598058. Evaluation N=133. |
| Worse erasure for each case | fail | -0.002655073138187 | 62 | Frequency Brier 0.05653397309, rule Brier 0.05918904623. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21396

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00244830463594058 | 68 | Frequency Brier 0.07593683244, rule Brier 0.07838513708. Evaluation N=133. |
| First clue erased | fail | -0.00103366916674209 | 68 | Frequency Brier 0.07593683244, rule Brier 0.07697050161. Evaluation N=133. |
| Second clue erased | fail | -0.000586345448629136 | 68 | Frequency Brier 0.07593683244, rule Brier 0.07652317789. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00418092426670462 | 68 | Frequency Brier 0.07593683244, rule Brier 0.08011775671. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21401

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.0030233368962 | 68 | Frequency Brier 0.05653397309, rule Brier 0.05955730999. Evaluation N=133. |
| First clue erased | fail | -0.00120208340489703 | 68 | Frequency Brier 0.05653397309, rule Brier 0.0577360565. Evaluation N=133. |
| Second clue erased | fail | -0.000622738792158024 | 68 | Frequency Brier 0.05653397309, rule Brier 0.05715671189. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00416200622153242 | 68 | Frequency Brier 0.05653397309, rule Brier 0.06069597931. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21406

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00242170538909896 | 42 | Frequency Brier 0.07593683244, rule Brier 0.07835853783. Evaluation N=133. |
| First clue erased | fail | -0.000268594520159773 | 42 | Frequency Brier 0.07593683244, rule Brier 0.07620542696. Evaluation N=133. |
| Second clue erased | fail | -0.000341152228749517 | 42 | Frequency Brier 0.07593683244, rule Brier 0.07627798467. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00226995062975739 | 42 | Frequency Brier 0.07593683244, rule Brier 0.07820678307. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21411

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.0067532038368854 | 42 | Frequency Brier 0.05653397309, rule Brier 0.06328717693. Evaluation N=133. |
| First clue erased | fail | -0.00129196852997889 | 42 | Frequency Brier 0.05653397309, rule Brier 0.05782594162. Evaluation N=133. |
| Second clue erased | fail | -0.000381482820456608 | 42 | Frequency Brier 0.05653397309, rule Brier 0.05691545591. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00331550093121401 | 42 | Frequency Brier 0.05653397309, rule Brier 0.05984947402. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21416

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000901849914560521 | 56 | Frequency Brier 0.07593683244, rule Brier 0.07683868235. Evaluation N=133. |
| First clue erased | pass | 0.00141061861235114 | 56 | Frequency Brier 0.07593683244, rule Brier 0.07452621383. Evaluation N=133. |
| Second clue erased | fail | -0.00141500546123735 | 56 | Frequency Brier 0.07593683244, rule Brier 0.0773518379. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00261704179776286 | 56 | Frequency Brier 0.07593683244, rule Brier 0.07855387424. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21421

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000414706475830251 | 56 | Frequency Brier 0.05653397309, rule Brier 0.05694867957. Evaluation N=133. |
| First clue erased | pass | 0.000549368302410029 | 56 | Frequency Brier 0.05653397309, rule Brier 0.05598460479. Evaluation N=133. |
| Second clue erased | fail | -0.000865879312733644 | 56 | Frequency Brier 0.05653397309, rule Brier 0.05739985241. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00186645764191132 | 56 | Frequency Brier 0.05653397309, rule Brier 0.05840043074. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21426

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000129800660093174 | 45 | Frequency Brier 0.07593683244, rule Brier 0.0760666331. Evaluation N=133. |
| First clue erased | pass | 9.41588258082382e-05 | 45 | Frequency Brier 0.07593683244, rule Brier 0.07584267361. Evaluation N=133. |
| Second clue erased | fail | -0.00022762481114505 | 45 | Frequency Brier 0.07593683244, rule Brier 0.07616445725. Evaluation N=133. |
| Worse erasure for each case | fail | -0.0006784781053812 | 45 | Frequency Brier 0.07593683244, rule Brier 0.07661531054. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21431

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000109221334865094 | 45 | Frequency Brier 0.05653397309, rule Brier 0.05664319443. Evaluation N=133. |
| First clue erased | pass | 0.000110129659698747 | 45 | Frequency Brier 0.05653397309, rule Brier 0.05642384343. Evaluation N=133. |
| Second clue erased | fail | -0.000301514716225089 | 45 | Frequency Brier 0.05653397309, rule Brier 0.05683548781. Evaluation N=133. |
| Worse erasure for each case | fail | -0.000939576580365323 | 45 | Frequency Brier 0.05653397309, rule Brier 0.05747354967. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21436

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000741014252445285 | 65 | Frequency Brier 0.07593683244, rule Brier 0.07667784669. Evaluation N=133. |
| First clue erased | fail | -9.21715142062074e-05 | 65 | Frequency Brier 0.07593683244, rule Brier 0.07602900395. Evaluation N=133. |
| Second clue erased | fail | -0.00054732338382818 | 65 | Frequency Brier 0.07593683244, rule Brier 0.07648415582. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00192651578861923 | 65 | Frequency Brier 0.07593683244, rule Brier 0.07786334823. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21441

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00111111975587343 | 65 | Frequency Brier 0.05653397309, rule Brier 0.05764509285. Evaluation N=133. |
| First clue erased | pass | 0.000421386797274409 | 65 | Frequency Brier 0.05653397309, rule Brier 0.0561125863. Evaluation N=133. |
| Second clue erased | fail | -0.0007618473641176 | 65 | Frequency Brier 0.05653397309, rule Brier 0.05729582046. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00171430140589372 | 65 | Frequency Brier 0.05653397309, rule Brier 0.0582482745. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21446

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000214567239317981 | 56 | Frequency Brier 0.07593683244, rule Brier 0.07615139968. Evaluation N=133. |
| First clue erased | fail | -7.45422519481259e-05 | 56 | Frequency Brier 0.07593683244, rule Brier 0.07601137469. Evaluation N=133. |
| Second clue erased | fail | -0.000136970165436068 | 56 | Frequency Brier 0.07593683244, rule Brier 0.0760738026. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00029510560558782 | 56 | Frequency Brier 0.07593683244, rule Brier 0.07623193805. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21451

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000639962148612297 | 56 | Frequency Brier 0.05653397309, rule Brier 0.05717393524. Evaluation N=133. |
| First clue erased | fail | -0.000149560311677517 | 56 | Frequency Brier 0.05653397309, rule Brier 0.05668353341. Evaluation N=133. |
| Second clue erased | fail | -0.000277493987245463 | 56 | Frequency Brier 0.05653397309, rule Brier 0.05681146708. Evaluation N=133. |
| Worse erasure for each case | fail | -0.000842300044738932 | 56 | Frequency Brier 0.05653397309, rule Brier 0.05737627314. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21456

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000418452710034226 | 55 | Frequency Brier 0.07593683244, rule Brier 0.07551837973. Evaluation N=133. |
| First clue erased | fail | -3.21267655022661e-05 | 55 | Frequency Brier 0.07593683244, rule Brier 0.0759689592. Evaluation N=133. |
| Second clue erased | pass | 0.000297949555337892 | 55 | Frequency Brier 0.07593683244, rule Brier 0.07563888288. Evaluation N=133. |
| Worse erasure for each case | fail | -0.000728753058404225 | 55 | Frequency Brier 0.07593683244, rule Brier 0.0766655855. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21461

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 1.47447687865385e-05 | 55 | Frequency Brier 0.05653397309, rule Brier 0.05651922832. Evaluation N=133. |
| First clue erased | pass | 2.70248818368818e-06 | 55 | Frequency Brier 0.05653397309, rule Brier 0.05653127061. Evaluation N=133. |
| Second clue erased | pass | 3.82959511836811e-06 | 55 | Frequency Brier 0.05653397309, rule Brier 0.0565301435. Evaluation N=133. |
| Worse erasure for each case | fail | -3.36193046756028e-05 | 55 | Frequency Brier 0.05653397309, rule Brier 0.0565675924. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21466

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00137320832636495 | 31 | Frequency Brier 0.07593683244, rule Brier 0.07731004077. Evaluation N=133. |
| First clue erased | fail | -0.000121093021382204 | 31 | Frequency Brier 0.07593683244, rule Brier 0.07605792546. Evaluation N=133. |
| Second clue erased | fail | -0.00034591767080569 | 31 | Frequency Brier 0.07593683244, rule Brier 0.07628275011. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00155767575676999 | 31 | Frequency Brier 0.07593683244, rule Brier 0.0774945082. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21471

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00140101315997793 | 31 | Frequency Brier 0.05653397309, rule Brier 0.05793498625. Evaluation N=133. |
| First clue erased | fail | -0.000381309002491073 | 31 | Frequency Brier 0.05653397309, rule Brier 0.0569152821. Evaluation N=133. |
| Second clue erased | fail | -0.000225148169956231 | 31 | Frequency Brier 0.05653397309, rule Brier 0.05675912126. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00118831453798098 | 31 | Frequency Brier 0.05653397309, rule Brier 0.05772228763. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21476

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -2.09005625599612e-06 | 20 | Frequency Brier 0.07593683244, rule Brier 0.0759389225. Evaluation N=133. |
| First clue erased | pass | 0.00021157811683184 | 20 | Frequency Brier 0.07593683244, rule Brier 0.07572525432. Evaluation N=133. |
| Second clue erased | fail | -0.000158864192114944 | 20 | Frequency Brier 0.07593683244, rule Brier 0.07609569663. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00190923525767567 | 20 | Frequency Brier 0.07593683244, rule Brier 0.0778460677. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21481

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 4.18156585347967e-05 | 20 | Frequency Brier 0.05653397309, rule Brier 0.05649215743. Evaluation N=133. |
| First clue erased | pass | 9.79317711608321e-05 | 20 | Frequency Brier 0.05653397309, rule Brier 0.05643604132. Evaluation N=133. |
| Second clue erased | fail | -2.60254053931624e-05 | 20 | Frequency Brier 0.05653397309, rule Brier 0.0565599985. Evaluation N=133. |
| Worse erasure for each case | fail | -0.000749862688791327 | 20 | Frequency Brier 0.05653397309, rule Brier 0.05728383578. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21486

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000326119708966996 | 63 | Frequency Brier 0.07593683244, rule Brier 0.07626295215. Evaluation N=133. |
| First clue erased | fail | -0.00148343345432529 | 63 | Frequency Brier 0.07593683244, rule Brier 0.07742026589. Evaluation N=133. |
| Second clue erased | fail | -0.000399579710506096 | 63 | Frequency Brier 0.07593683244, rule Brier 0.07633641215. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00382386099507798 | 63 | Frequency Brier 0.07593683244, rule Brier 0.07976069343. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21491

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000401269929956295 | 63 | Frequency Brier 0.05653397309, rule Brier 0.05693524302. Evaluation N=133. |
| First clue erased | fail | -0.00142855008513091 | 63 | Frequency Brier 0.05653397309, rule Brier 0.05796252318. Evaluation N=133. |
| Second clue erased | fail | -0.000442061770281978 | 63 | Frequency Brier 0.05653397309, rule Brier 0.05697603486. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00387062223944607 | 63 | Frequency Brier 0.05653397309, rule Brier 0.06040459533. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21496

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000949136937579517 | 70 | Frequency Brier 0.07593683244, rule Brier 0.07688596938. Evaluation N=133. |
| First clue erased | fail | -0.00148047157273171 | 70 | Frequency Brier 0.07593683244, rule Brier 0.07741730401. Evaluation N=133. |
| Second clue erased | fail | -0.000933113293692056 | 70 | Frequency Brier 0.07593683244, rule Brier 0.07686994573. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00562057652676867 | 70 | Frequency Brier 0.07593683244, rule Brier 0.08155740897. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21501

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00062413206597127 | 70 | Frequency Brier 0.05653397309, rule Brier 0.05715810516. Evaluation N=133. |
| First clue erased | fail | -0.00112095685036723 | 70 | Frequency Brier 0.05653397309, rule Brier 0.05765492994. Evaluation N=133. |
| Second clue erased | fail | -0.000601586540057486 | 70 | Frequency Brier 0.05653397309, rule Brier 0.05713555963. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00397306305318055 | 70 | Frequency Brier 0.05653397309, rule Brier 0.06050703615. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21506

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00048696767392524 | 49 | Frequency Brier 0.07593683244, rule Brier 0.07642380011. Evaluation N=133. |
| First clue erased | fail | -0.000354364197928406 | 49 | Frequency Brier 0.07593683244, rule Brier 0.07629119664. Evaluation N=133. |
| Second clue erased | fail | -0.000515289992345264 | 49 | Frequency Brier 0.07593683244, rule Brier 0.07645212243. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00270895664703864 | 49 | Frequency Brier 0.07593683244, rule Brier 0.07864578909. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21511

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000211828569319832 | 49 | Frequency Brier 0.05653397309, rule Brier 0.05674580166. Evaluation N=133. |
| First clue erased | fail | -0.000761586983344852 | 49 | Frequency Brier 0.05653397309, rule Brier 0.05729556008. Evaluation N=133. |
| Second clue erased | fail | -0.000220373215646434 | 49 | Frequency Brier 0.05653397309, rule Brier 0.05675434631. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00212709695169412 | 49 | Frequency Brier 0.05653397309, rule Brier 0.05866107005. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21516

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000264482410048339 | 57 | Frequency Brier 0.07593683244, rule Brier 0.07567235003. Evaluation N=133. |
| First clue erased | pass | 0.00122275101764276 | 57 | Frequency Brier 0.07593683244, rule Brier 0.07471408142. Evaluation N=133. |
| Second clue erased | fail | -0.00108347993427792 | 57 | Frequency Brier 0.07593683244, rule Brier 0.07702031237. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00206903887670677 | 57 | Frequency Brier 0.07593683244, rule Brier 0.07800587132. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21521

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000726297800228842 | 57 | Frequency Brier 0.05653397309, rule Brier 0.05726027089. Evaluation N=133. |
| First clue erased | pass | 0.000525226326914527 | 57 | Frequency Brier 0.05653397309, rule Brier 0.05600874677. Evaluation N=133. |
| Second clue erased | fail | -0.000751724961697189 | 57 | Frequency Brier 0.05653397309, rule Brier 0.05728569806. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00166038126936707 | 57 | Frequency Brier 0.05653397309, rule Brier 0.05819435436. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21526

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00226274317846901 | 47 | Frequency Brier 0.07593683244, rule Brier 0.07819957562. Evaluation N=133. |
| First clue erased | pass | 0.000285085724962456 | 47 | Frequency Brier 0.07593683244, rule Brier 0.07565174671. Evaluation N=133. |
| Second clue erased | fail | -0.000977681555703311 | 47 | Frequency Brier 0.07593683244, rule Brier 0.076914514. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00277180069359738 | 47 | Frequency Brier 0.07593683244, rule Brier 0.07870863313. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21531

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00164825394390627 | 47 | Frequency Brier 0.05653397309, rule Brier 0.05818222704. Evaluation N=133. |
| First clue erased | pass | 0.000130222178369423 | 47 | Frequency Brier 0.05653397309, rule Brier 0.05640375092. Evaluation N=133. |
| Second clue erased | fail | -0.000582495512721645 | 47 | Frequency Brier 0.05653397309, rule Brier 0.05711646861. Evaluation N=133. |
| Worse erasure for each case | fail | -0.0017013427871326 | 47 | Frequency Brier 0.05653397309, rule Brier 0.05823531588. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21536

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00166052787241537 | 72 | Frequency Brier 0.07593683244, rule Brier 0.07759736031. Evaluation N=133. |
| First clue erased | fail | -0.000404158463991403 | 72 | Frequency Brier 0.07593683244, rule Brier 0.0763409909. Evaluation N=133. |
| Second clue erased | fail | -0.00152991461215547 | 72 | Frequency Brier 0.07593683244, rule Brier 0.07746674705. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00474349443863305 | 72 | Frequency Brier 0.07593683244, rule Brier 0.08068032688. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21541

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000261710123339427 | 72 | Frequency Brier 0.05653397309, rule Brier 0.05627226297. Evaluation N=133. |
| First clue erased | pass | 0.000422472370789781 | 72 | Frequency Brier 0.05653397309, rule Brier 0.05611150072. Evaluation N=133. |
| Second clue erased | fail | -0.000870143114200278 | 72 | Frequency Brier 0.05653397309, rule Brier 0.05740411621. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00196672558578762 | 72 | Frequency Brier 0.05653397309, rule Brier 0.05850069868. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21546

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00070930310592815 | 58 | Frequency Brier 0.07593683244, rule Brier 0.07522752933. Evaluation N=133. |
| First clue erased | pass | 0.000242559846833718 | 58 | Frequency Brier 0.07593683244, rule Brier 0.07569427259. Evaluation N=133. |
| Second clue erased | pass | 0.000854197362971862 | 58 | Frequency Brier 0.07593683244, rule Brier 0.07508263508. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00128181354172689 | 58 | Frequency Brier 0.07593683244, rule Brier 0.07721864598. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21551

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 9.45062895394491e-05 | 58 | Frequency Brier 0.05653397309, rule Brier 0.0564394668. Evaluation N=133. |
| First clue erased | pass | 7.3271854302337e-05 | 58 | Frequency Brier 0.05653397309, rule Brier 0.05646070124. Evaluation N=133. |
| Second clue erased | pass | 0.000185155930431696 | 58 | Frequency Brier 0.05653397309, rule Brier 0.05634881716. Evaluation N=133. |
| Worse erasure for each case | fail | -0.000408992747547798 | 58 | Frequency Brier 0.05653397309, rule Brier 0.05694296584. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21556

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000432161227792563 | 62 | Frequency Brier 0.07593683244, rule Brier 0.07550467121. Evaluation N=133. |
| First clue erased | fail | -0.000177835973952614 | 62 | Frequency Brier 0.07593683244, rule Brier 0.07611466841. Evaluation N=133. |
| Second clue erased | pass | 0.00109943951763594 | 62 | Frequency Brier 0.07593683244, rule Brier 0.07483739292. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00277275701084036 | 62 | Frequency Brier 0.07593683244, rule Brier 0.07870958945. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 21561

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000608783965623666 | 62 | Frequency Brier 0.05653397309, rule Brier 0.05592518913. Evaluation N=133. |
| First clue erased | pass | 0.000274162366692796 | 62 | Frequency Brier 0.05653397309, rule Brier 0.05625981073. Evaluation N=133. |
| Second clue erased | pass | 0.000345602122084288 | 62 | Frequency Brier 0.05653397309, rule Brier 0.05618837097. Evaluation N=133. |
| Worse erasure for each case | fail | -0.000940249793177354 | 62 | Frequency Brier 0.05653397309, rule Brier 0.05747422289. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21566

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000188309582947868 | 39 | Frequency Brier 0.07593683244, rule Brier 0.07612514202. Evaluation N=133. |
| First clue erased | fail | -6.5974293797233e-05 | 39 | Frequency Brier 0.07593683244, rule Brier 0.07600280673. Evaluation N=133. |
| Second clue erased | pass | 0.000207257379139583 | 39 | Frequency Brier 0.07593683244, rule Brier 0.07572957506. Evaluation N=133. |
| Worse erasure for each case | fail | -0.00143919472780873 | 39 | Frequency Brier 0.07593683244, rule Brier 0.07737602717. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21571

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000354080089902627 | 39 | Frequency Brier 0.05653397309, rule Brier 0.056179893. Evaluation N=133. |
| First clue erased | pass | 0.000166931136856667 | 39 | Frequency Brier 0.05653397309, rule Brier 0.05636704196. Evaluation N=133. |
| Second clue erased | pass | 8.1711625258836e-05 | 39 | Frequency Brier 0.05653397309, rule Brier 0.05645226147. Evaluation N=133. |
| Worse erasure for each case | fail | -0.000446226366186665 | 39 | Frequency Brier 0.05653397309, rule Brier 0.05698019946. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 21576

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000521648003934644 | 39 | Frequency Brier 0.07593683244, rule Brier 0.07645848044. Evaluation N=133. |
| First clue erased | fail | -2.82463091276913e-05 | 39 | Frequency Brier 0.07593683244, rule Brier 0.07596507875. Evaluation N=133. |
| Second clue erased | fail | -3.56266835932623e-05 | 39 | Frequency Brier 0.07593683244, rule Brier 0.07597245912. Evaluation N=133. |
| Worse erasure for each case | fail | -7.09522231099602e-05 | 39 | Frequency Brier 0.07593683244, rule Brier 0.07600778466. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21581

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -1.90401079256802e-05 | 39 | Frequency Brier 0.05653397309, rule Brier 0.0565530132. Evaluation N=133. |
| First clue erased | fail | -8.10650545059188e-06 | 39 | Frequency Brier 0.05653397309, rule Brier 0.0565420796. Evaluation N=133. |
| Second clue erased | fail | -8.21842344130713e-06 | 39 | Frequency Brier 0.05653397309, rule Brier 0.05654219152. Evaluation N=133. |
| Worse erasure for each case | fail | -8.88457496423661e-06 | 39 | Frequency Brier 0.05653397309, rule Brier 0.05654285767. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21586

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible. Failed — First clue erased, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000847569227876654 | 110 | Frequency Brier 0.07593683244, rule Brier 0.07508926321. Evaluation N=133. |
| First clue erased | fail | -3.54692069148427e-05 | 110 | Frequency Brier 0.07593683244, rule Brier 0.07597230165. Evaluation N=133. |
| Second clue erased | fail | -3.23176834903793e-05 | 110 | Frequency Brier 0.07593683244, rule Brier 0.07596915012. Evaluation N=133. |
| Worse erasure for each case | fail | -4.22321161902967e-05 | 110 | Frequency Brier 0.07593683244, rule Brier 0.07597906456. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 27 and UAD sphere coordinates (0.657534246575342, 0, -0.753424657534246).

## Phase 21591

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible. Failed — First clue erased, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000521447318210286 | 110 | Frequency Brier 0.05653397309, rule Brier 0.05601252578. Evaluation N=133. |
| First clue erased | fail | -1.06340641367608e-05 | 110 | Frequency Brier 0.05653397309, rule Brier 0.05654460716. Evaluation N=133. |
| Second clue erased | fail | -8.18889415202251e-06 | 110 | Frequency Brier 0.05653397309, rule Brier 0.05654216199. Evaluation N=133. |
| Worse erasure for each case | fail | -1.66025691531249e-05 | 110 | Frequency Brier 0.05653397309, rule Brier 0.05655057566. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 27 and UAD sphere coordinates (0.657534246575342, 0, -0.753424657534246).

## Phase 21596

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible. Failed — First clue erased, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000235374569777375 | 97 | Frequency Brier 0.07593683244, rule Brier 0.07570145787. Evaluation N=133. |
| First clue erased | fail | -3.24629588105835e-05 | 97 | Frequency Brier 0.07593683244, rule Brier 0.0759692954. Evaluation N=133. |
| Second clue erased | fail | -3.33514391380463e-05 | 97 | Frequency Brier 0.07593683244, rule Brier 0.07597018388. Evaluation N=133. |
| Worse erasure for each case | fail | -5.70078929475887e-05 | 97 | Frequency Brier 0.07593683244, rule Brier 0.07599384033. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 27 and UAD sphere coordinates (0.657534246575342, 0, -0.753424657534246).

## Phase 21601

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible. Failed — First clue erased, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 4.7516676158238e-05 | 97 | Frequency Brier 0.05653397309, rule Brier 0.05648645642. Evaluation N=133. |
| First clue erased | fail | -8.29894037256834e-06 | 97 | Frequency Brier 0.05653397309, rule Brier 0.05654227203. Evaluation N=133. |
| Second clue erased | fail | -8.19494514049668e-06 | 97 | Frequency Brier 0.05653397309, rule Brier 0.05654216804. Evaluation N=133. |
| Worse erasure for each case | fail | -1.19399309506246e-05 | 97 | Frequency Brier 0.05653397309, rule Brier 0.05654591302. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 27 and UAD sphere coordinates (0.657534246575342, 0, -0.753424657534246).

## Phase 21606

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -2.95426191568443e-05 | 91 | Frequency Brier 0.07593683244, rule Brier 0.07596637506. Evaluation N=133. |
| First clue erased | fail | -3.29815228362618e-05 | 91 | Frequency Brier 0.07593683244, rule Brier 0.07596981396. Evaluation N=133. |
| Second clue erased | fail | -3.88050943188195e-05 | 91 | Frequency Brier 0.07593683244, rule Brier 0.07597563753. Evaluation N=133. |
| Worse erasure for each case | fail | -0.000115722341300126 | 91 | Frequency Brier 0.07593683244, rule Brier 0.07605255478. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21611

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00032328093866095 | 91 | Frequency Brier 0.05653397309, rule Brier 0.05685725403. Evaluation N=133. |
| First clue erased | fail | -3.81772224560678e-06 | 91 | Frequency Brier 0.05653397309, rule Brier 0.05653779082. Evaluation N=133. |
| Second clue erased | fail | -8.04833597724264e-06 | 91 | Frequency Brier 0.05653397309, rule Brier 0.05654202143. Evaluation N=133. |
| Worse erasure for each case | fail | -4.52382505328822e-05 | 91 | Frequency Brier 0.05653397309, rule Brier 0.05657921134. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21616

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00070734840725048 | 113 | Frequency Brier 0.07593683244, rule Brier 0.07664418085. Evaluation N=133. |
| First clue erased | fail | -3.56426871021831e-05 | 113 | Frequency Brier 0.07593683244, rule Brier 0.07597247513. Evaluation N=133. |
| Second clue erased | fail | -3.02013871380374e-05 | 113 | Frequency Brier 0.07593683244, rule Brier 0.07596703383. Evaluation N=133. |
| Worse erasure for each case | fail | -3.79606533285615e-05 | 113 | Frequency Brier 0.07593683244, rule Brier 0.07597479309. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21621

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000184996969722268 | 113 | Frequency Brier 0.05653397309, rule Brier 0.05671897006. Evaluation N=133. |
| First clue erased | fail | -9.53993994210617e-06 | 113 | Frequency Brier 0.05653397309, rule Brier 0.05654351303. Evaluation N=133. |
| Second clue erased | fail | -7.34387038853201e-06 | 113 | Frequency Brier 0.05653397309, rule Brier 0.05654131696. Evaluation N=133. |
| Worse erasure for each case | fail | -1.10954181692241e-05 | 113 | Frequency Brier 0.05653397309, rule Brier 0.05654506851. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21626

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000212884851168077 | 92 | Frequency Brier 0.07593683244, rule Brier 0.07614971729. Evaluation N=133. |
| First clue erased | fail | -2.72131870243802e-05 | 92 | Frequency Brier 0.07593683244, rule Brier 0.07596404563. Evaluation N=133. |
| Second clue erased | fail | -4.14679069261348e-05 | 92 | Frequency Brier 0.07593683244, rule Brier 0.07597830035. Evaluation N=133. |
| Worse erasure for each case | fail | -6.96993030488563e-05 | 92 | Frequency Brier 0.07593683244, rule Brier 0.07600653174. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21631

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -6.22165971043212e-05 | 92 | Frequency Brier 0.05653397309, rule Brier 0.05659618969. Evaluation N=133. |
| First clue erased | fail | -7.24174508538733e-06 | 92 | Frequency Brier 0.05653397309, rule Brier 0.05654121484. Evaluation N=133. |
| Second clue erased | fail | -1.05598207041369e-05 | 92 | Frequency Brier 0.05653397309, rule Brier 0.05654453291. Evaluation N=133. |
| Worse erasure for each case | fail | -1.74784060703453e-05 | 92 | Frequency Brier 0.05653397309, rule Brier 0.0565514515. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21636

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible. Failed — First clue erased, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000195987242173623 | 98 | Frequency Brier 0.07593683244, rule Brier 0.0757408452. Evaluation N=133. |
| First clue erased | fail | -3.26722856330702e-05 | 98 | Frequency Brier 0.07593683244, rule Brier 0.07596950473. Evaluation N=133. |
| Second clue erased | fail | -6.87666725124048e-05 | 98 | Frequency Brier 0.07593683244, rule Brier 0.07600559911. Evaluation N=133. |
| Worse erasure for each case | fail | -0.000178131888328339 | 98 | Frequency Brier 0.07593683244, rule Brier 0.07611496433. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 27 and UAD sphere coordinates (0.657534246575342, 0, -0.753424657534246).

## Phase 21641

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000154203234926681 | 98 | Frequency Brier 0.05653397309, rule Brier 0.05668817633. Evaluation N=133. |
| First clue erased | fail | -7.75231777364049e-06 | 98 | Frequency Brier 0.05653397309, rule Brier 0.05654172541. Evaluation N=133. |
| Second clue erased | fail | -4.58666534948471e-06 | 98 | Frequency Brier 0.05653397309, rule Brier 0.05653855976. Evaluation N=133. |
| Worse erasure for each case | fail | -1.91298343182114e-05 | 98 | Frequency Brier 0.05653397309, rule Brier 0.05655310293. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21646

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000618824431107737 | 114 | Frequency Brier 0.07593683244, rule Brier 0.07655565687. Evaluation N=133. |
| First clue erased | fail | -2.93270292636566e-05 | 114 | Frequency Brier 0.07593683244, rule Brier 0.07596615947. Evaluation N=133. |
| Second clue erased | fail | -1.40212579405191e-05 | 114 | Frequency Brier 0.07593683244, rule Brier 0.0759508537. Evaluation N=133. |
| Worse erasure for each case | fail | -5.36959457409919e-05 | 114 | Frequency Brier 0.07593683244, rule Brier 0.07599052839. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21651

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000476274795869612 | 114 | Frequency Brier 0.05653397309, rule Brier 0.05701024789. Evaluation N=133. |
| First clue erased | fail | -7.06173692418405e-06 | 114 | Frequency Brier 0.05653397309, rule Brier 0.05654103483. Evaluation N=133. |
| Second clue erased | fail | -1.58877396703311e-06 | 114 | Frequency Brier 0.05653397309, rule Brier 0.05653556187. Evaluation N=133. |
| Worse erasure for each case | fail | -2.02481573834054e-05 | 114 | Frequency Brier 0.05653397309, rule Brier 0.05655422125. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21656

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000546621383924625 | 117 | Frequency Brier 0.07593683244, rule Brier 0.07648345382. Evaluation N=133. |
| First clue erased | fail | -3.16898309077884e-05 | 111 | Frequency Brier 0.07593683244, rule Brier 0.07596852227. Evaluation N=133. |
| Second clue erased | pass | 3.25354237276226e-05 | 117 | Frequency Brier 0.07593683244, rule Brier 0.07590429702. Evaluation N=133. |
| Worse erasure for each case | fail | -0.000118490571828916 | 111 | Frequency Brier 0.07593683244, rule Brier 0.07605532301. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21661

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -5.58860023064309e-05 | 117 | Frequency Brier 0.05653397309, rule Brier 0.0565898591. Evaluation N=133. |
| First clue erased | fail | -6.52083641796558e-06 | 111 | Frequency Brier 0.05653397309, rule Brier 0.05654049393. Evaluation N=133. |
| Second clue erased | pass | 1.55186066347415e-05 | 117 | Frequency Brier 0.05653397309, rule Brier 0.05651845449. Evaluation N=133. |
| Worse erasure for each case | fail | -5.2477650624147e-05 | 111 | Frequency Brier 0.05653397309, rule Brier 0.05658645074. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21666

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00138029225630462 | 70 | Frequency Brier 0.07593683244, rule Brier 0.0773171247. Evaluation N=133. |
| First clue erased | fail | -2.66846104027829e-05 | 70 | Frequency Brier 0.07593683244, rule Brier 0.07596351705. Evaluation N=133. |
| Second clue erased | pass | 2.99420016685314e-05 | 70 | Frequency Brier 0.07593683244, rule Brier 0.07590689044. Evaluation N=133. |
| Worse erasure for each case | fail | -0.000293755719926805 | 70 | Frequency Brier 0.07593683244, rule Brier 0.07623058816. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21671

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00037973111608991 | 70 | Frequency Brier 0.05653397309, rule Brier 0.05691370421. Evaluation N=133. |
| First clue erased | pass | 2.21200102984015e-05 | 70 | Frequency Brier 0.05653397309, rule Brier 0.05651185308. Evaluation N=133. |
| Second clue erased | pass | 1.94142026267233e-05 | 70 | Frequency Brier 0.05653397309, rule Brier 0.05651455889. Evaluation N=133. |
| Worse erasure for each case | fail | -0.000123242289523061 | 70 | Frequency Brier 0.05653397309, rule Brier 0.05665721538. Evaluation N=133. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).
