# Fault-tolerant follow-up questions · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 26123

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23123](../../question_series/browse/probes_enrichment.md#phase-23123) · [Earlier phase 23123](../../question_series/browse/probes_enrichment.md#phase-23123) (four_fail) · Follow [26124](#phase-26124) / [26125](#phase-26125)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.016062354589277 | 748 | Cross-fitted calibration. N=4124, baseline 0.1318230683, candidate 0.1157607137. |
| Evaluation Brier loss | pass | 0.014532080505133 | 1013 | Evaluation. N=4067, baseline 0.1314555123, candidate 0.1169234318. |
| Evaluation squared angular loss | pass | 0.046892711207108 | 1013 | Evaluation angular loss. N=4067, baseline 0.3501289057, candidate 0.3032361945. |
| Weakest evaluation block, Brier loss | pass | 0.012537145330082 | 1000 | Four block gains 0.01672415, 0.01410285, 0.01253715, 0.01476102. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1318230683, candidate 0.1157607137. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01672415, 0.01410285, 0.01253715, 0.01476102. Score 0.012537145330082. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26124 and 26125. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26124

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26123](#phase-26123) · [Earlier phase 23124](../../question_series/browse/probes_compression.md#phase-23124) (four_fail) · Follow [26126](#phase-26126)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.20954414765483 | 1013 | Clue absent 24/1013, present 240/1029; direction +1. |
| Evaluation rate difference | pass | 0.20963528703427 | 1019 | Clue absent 40/1035, present 253/1019; direction +1. |
| Matched evaluation difference | pass | 0.20743609272262 | 2054 | Matched 2054/2054 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.20865393276538 | 1019 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 24/1013, present 240/1029; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.20865393276538. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26126. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26125

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26123](#phase-26123) · [Earlier phase 23125](../../question_series/browse/probes_sphere.md#phase-23125) (mixed) · Follow [26127](#phase-26127)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.28975158718441 | 1040 | Clue absent 41/1040, present 343/1042; direction +1. |
| Evaluation rate difference | pass | 0.27041129587914 | 1006 | Clue absent 34/1007, present 306/1006; direction +1. |
| Matched evaluation difference | pass | 0.27180089065321 | 2013 | Matched 2013/2013 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.26941726009386 | 1006 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 41/1040, present 343/1042; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.26941726009386. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26127. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26126

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26124](#phase-26124) · [Earlier phase 23126](../../question_series/browse/probes_erasure.md#phase-23126) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0010981817700159 | 492 | Ordinary brier. N=2054, baseline 0.1142617126, candidate 0.1131635308. |
| Ordinary midpoint, log loss | pass | 0.0038749973934156 | 492 | Ordinary log. N=2054, baseline 0.3735875547, candidate 0.3697125573. |
| Sphere midpoint, Brier loss | pass | 0.001065412499888 | 492 | Sphere brier. N=2054, baseline 0.1141381853, candidate 0.1130727728. |
| Sphere midpoint, log loss | pass | 0.0042512600780282 | 492 | Sphere log. N=2054, baseline 0.3718392699, candidate 0.3675880098. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2054, baseline 0.1142617126, candidate 0.1131635308. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a central-band probe for counts two through five]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2054, baseline 0.3718392699, candidate 0.3675880098. Score 0.0042512600780282. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26127

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26125](#phase-26125) · [Earlier phase 23127](../../question_series/browse/probes_overlap.md#phase-23127) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00096790581216513 | 503 | Ordinary brier. N=2013, baseline 0.1262873442, candidate 0.1253194384. |
| Ordinary midpoint, log loss | pass | 0.0027093000175593 | 503 | Ordinary log. N=2013, baseline 0.4043207572, candidate 0.4016114572. |
| Sphere midpoint, Brier loss | pass | 0.0010117292008283 | 503 | Sphere brier. N=2013, baseline 0.1256023004, candidate 0.1245905712. |
| Sphere midpoint, log loss | pass | 0.0033586892586894 | 503 | Sphere log. N=2013, baseline 0.4002768932, candidate 0.3969182039. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2013, baseline 0.1262873442, candidate 0.1253194384. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an endpoint probe for zero or seven]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2013, baseline 0.4002768932, candidate 0.3969182039. Score 0.0033586892586894. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26128

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23128](../../question_series/browse/probes_enrichment.md#phase-23128) · [Earlier phase 23128](../../question_series/browse/probes_enrichment.md#phase-23128) (four_fail) · Follow [26129](#phase-26129) / [26130](#phase-26130)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.028485491780548 | 736 | Cross-fitted calibration. N=4124, baseline 0.2000342295, candidate 0.1715487377. |
| Evaluation Brier loss | pass | 0.03356590294789 | 1003 | Evaluation. N=4067, baseline 0.2025510538, candidate 0.1689851509. |
| Evaluation squared angular loss | pass | 0.081417614380907 | 1003 | Evaluation angular loss. N=4067, baseline 0.5116721181, candidate 0.4302545037. |
| Weakest evaluation block, Brier loss | pass | 0.028349903510142 | 1000 | Four block gains 0.03773841, 0.03712043, 0.0313485, 0.0283499. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.2000342295, candidate 0.1715487377. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an endpoint probe for zero or seven]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03773841, 0.03712043, 0.0313485, 0.0283499. Score 0.028349903510142. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26129 and 26130. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26129

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26128](#phase-26128) · [Earlier phase 23129](../../question_series/browse/probes_compression.md#phase-23129) (four_fail) · Follow [26131](#phase-26131)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.33464668554491 | 1003 | Clue absent 92/1003, present 443/1039; direction +1. |
| Evaluation rate difference | pass | 0.37882881814862 | 1009 | Clue absent 94/1045, present 473/1009; direction +1. |
| Matched evaluation difference | pass | 0.37796654157255 | 2054 | Matched 2054/2054 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.37783773787112 | 1009 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 92/1003, present 443/1039; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.37783773787112. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26131. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26130

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26128](#phase-26128) · [Earlier phase 23130](../../question_series/browse/probes_sphere.md#phase-23130) (mixed) · Follow [26132](#phase-26132)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.3416905497038 | 1016 | Clue absent 117/1016, present 487/1066; direction +1. |
| Evaluation rate difference | pass | 0.35800470545473 | 982 | Clue absent 117/1031, present 463/982; direction +1. |
| Matched evaluation difference | pass | 0.36143117901679 | 2013 | Matched 2013/2013 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.35698637551583 | 982 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 117/1016, present 487/1066; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.35698637551583. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26132. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26131

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26129](#phase-26129) · [Earlier phase 23131](../../question_series/browse/probes_erasure.md#phase-23131) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.019173600990281 | 495 | Ordinary brier. N=2054, baseline 0.175458711, candidate 0.15628511. |
| Ordinary midpoint, log loss | pass | 0.046417290066911 | 495 | Ordinary log. N=2054, baseline 0.5251538185, candidate 0.4787365284. |
| Sphere midpoint, Brier loss | pass | 0.021184692312517 | 495 | Sphere brier. N=2054, baseline 0.1750237917, candidate 0.1538390994. |
| Sphere midpoint, log loss | pass | 0.058884255996891 | 495 | Sphere log. N=2054, baseline 0.5232551934, candidate 0.4643709374. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2054, baseline 0.175458711, candidate 0.15628511. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2054, baseline 0.5232551934, candidate 0.4643709374. Score 0.058884255996891. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26132

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26130](#phase-26130) · [Earlier phase 23132](../../question_series/browse/probes_overlap.md#phase-23132) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.023135134053203 | 503 | Ordinary brier. N=2013, baseline 0.1818588147, candidate 0.1587236806. |
| Ordinary midpoint, log loss | pass | 0.055542010441516 | 503 | Ordinary log. N=2013, baseline 0.5427341693, candidate 0.4871921588. |
| Sphere midpoint, Brier loss | pass | 0.025921367662828 | 503 | Sphere brier. N=2013, baseline 0.1813880781, candidate 0.1554667104. |
| Sphere midpoint, log loss | pass | 0.070232864139218 | 503 | Sphere log. N=2013, baseline 0.5410735902, candidate 0.4708407261. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2013, baseline 0.1818588147, candidate 0.1587236806. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2013, baseline 0.5410735902, candidate 0.4708407261. Score 0.070232864139218. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26133

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23133](../../question_series/browse/probes_enrichment.md#phase-23133) · [Earlier phase 23133](../../question_series/browse/probes_enrichment.md#phase-23133) (four_fail) · Follow [26134](#phase-26134) / [26135](#phase-26135)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.015736787873518 | 724 | Cross-fitted calibration. N=4124, baseline 0.1325115953, candidate 0.1167748075. |
| Evaluation Brier loss | pass | 0.014402312256634 | 989 | Evaluation. N=4067, baseline 0.1312934454, candidate 0.1168911332. |
| Evaluation squared angular loss | pass | 0.046617451535521 | 989 | Evaluation angular loss. N=4067, baseline 0.3503986095, candidate 0.3037811579. |
| Weakest evaluation block, Brier loss | pass | 0.012322331352387 | 989 | Four block gains 0.01626199, 0.01486316, 0.01232233, 0.01418064. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1325115953, candidate 0.1167748075. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01626199, 0.01486316, 0.01232233, 0.01418064. Score 0.012322331352387. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26134 and 26135. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26134

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26133](#phase-26133) · [Earlier phase 23134](../../question_series/browse/probes_compression.md#phase-23134) (four_fail) · Follow [26136](#phase-26136)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23357607406204 | 989 | Clue absent 26/989, present 270/1039; direction +1. |
| Evaluation rate difference | pass | 0.21698294200168 | 1009 | Clue absent 41/1059, present 258/1009; direction +1. |
| Matched evaluation difference | pass | 0.21882302714035 | 2068 | Matched 2068/2068 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21599186172418 | 1009 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 26/989, present 270/1039; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21599186172418. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26136. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26135

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26133](#phase-26133) · [Earlier phase 23135](../../question_series/browse/probes_sphere.md#phase-23135) (mixed) · Follow [26137](#phase-26137)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.26664043830507 | 1032 | Clue absent 39/1064, present 313/1032; direction +1. |
| Evaluation rate difference | pass | 0.26268914058683 | 983 | Clue absent 33/983, present 301/1016; direction +1. |
| Matched evaluation difference | pass | 0.26438458695158 | 1999 | Matched 1999/1999 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.26167184658886 | 983 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 39/1064, present 313/1032; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.26167184658886. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26137. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26136

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26134](#phase-26134) · [Earlier phase 23136](../../question_series/browse/probes_erasure.md#phase-23136) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.009022550372933 | 488 | Ordinary brier. N=2068, baseline 0.1144320084, candidate 0.1054094581. |
| Ordinary midpoint, log loss | pass | 0.028689657026787 | 488 | Ordinary log. N=2068, baseline 0.3743611285, candidate 0.3456714715. |
| Sphere midpoint, Brier loss | pass | 0.0089147576931711 | 488 | Sphere brier. N=2068, baseline 0.1141185566, candidate 0.1052037989. |
| Sphere midpoint, log loss | pass | 0.03236328822115 | 488 | Sphere log. N=2068, baseline 0.3716752934, candidate 0.3393120051. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2068, baseline 0.1144320084, candidate 0.1054094581. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2068, baseline 0.3716752934, candidate 0.3393120051. Score 0.03236328822115. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26137

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26135](#phase-26135) · [Earlier phase 23137](../../question_series/browse/probes_overlap.md#phase-23137) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.007985308398551 | 513 | Ordinary brier. N=1999, baseline 0.126121082, candidate 0.1181357736. |
| Ordinary midpoint, log loss | pass | 0.022410506868957 | 513 | Ordinary log. N=1999, baseline 0.4027690268, candidate 0.38035852. |
| Sphere midpoint, Brier loss | pass | 0.0081334886401441 | 513 | Sphere brier. N=1999, baseline 0.1256744532, candidate 0.1175409645. |
| Sphere midpoint, log loss | pass | 0.027091317634696 | 513 | Sphere log. N=1999, baseline 0.3995923176, candidate 0.3725009999. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1999, baseline 0.126121082, candidate 0.1181357736. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1999, baseline 0.3995923176, candidate 0.3725009999. Score 0.027091317634696. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26138

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23138](../../question_series/browse/probes_enrichment.md#phase-23138) · [Earlier phase 23138](../../question_series/browse/probes_enrichment.md#phase-23138) (mixed) · Follow [26139](#phase-26139) / [26140](#phase-26140)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.028166749939038 | 727 | Cross-fitted calibration. N=4124, baseline 0.2001742249, candidate 0.172007475. |
| Evaluation Brier loss | pass | 0.028800605980744 | 999 | Evaluation. N=4067, baseline 0.2025727987, candidate 0.1737721927. |
| Evaluation squared angular loss | pass | 0.069331143158464 | 999 | Evaluation angular loss. N=4067, baseline 0.511783471, candidate 0.4424523279. |
| Weakest evaluation block, Brier loss | pass | 0.023843325596319 | 999 | Four block gains 0.03749649, 0.02399231, 0.02384333, 0.02985312. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.2001742249, candidate 0.172007475. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a divisibility-by-three probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03749649, 0.02399231, 0.02384333, 0.02985312. Score 0.023843325596319. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26139 and 26140. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26139

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26138](#phase-26138) · [Earlier phase 23139](../../question_series/browse/probes_compression.md#phase-23139) (four_fail) · Follow [26141](#phase-26141)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.33342380281156 | 999 | Clue absent 106/1029, present 436/999; direction +1. |
| Evaluation rate difference | pass | 0.34783536074826 | 1019 | Clue absent 106/1019, present 474/1049; direction +1. |
| Matched evaluation difference | pass | 0.3482900889242 | 2068 | Matched 2068/2068 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.34685400647937 | 1019 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 106/1029, present 436/999; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.34685400647937. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26141. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26140

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26138](#phase-26138) · [Earlier phase 23140](../../question_series/browse/probes_sphere.md#phase-23140) (mixed) · Follow [26142](#phase-26142)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.33738344988345 | 1040 | Clue absent 124/1056, present 473/1040; direction +1. |
| Evaluation rate difference | pass | 0.33036715358865 | 991 | Clue absent 116/991, present 451/1008; direction +1. |
| Matched evaluation difference | pass | 0.33694873951392 | 1999 | Matched 1999/1999 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.32935807185303 | 991 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 124/1056, present 473/1040; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.32935807185303. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26142. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26141

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26139](#phase-26139) · [Earlier phase 23141](../../question_series/browse/probes_erasure.md#phase-23141) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.020119930136961 | 488 | Ordinary brier. N=2068, baseline 0.1798895803, candidate 0.1597696502. |
| Ordinary midpoint, log loss | pass | 0.049588668947242 | 488 | Ordinary log. N=2068, baseline 0.5368769935, candidate 0.4872883245. |
| Sphere midpoint, Brier loss | pass | 0.022341418554968 | 488 | Sphere brier. N=2068, baseline 0.1795613445, candidate 0.1572199259. |
| Sphere midpoint, log loss | pass | 0.062700384028978 | 488 | Sphere log. N=2068, baseline 0.5354874553, candidate 0.4727870712. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2068, baseline 0.1798895803, candidate 0.1597696502. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2068, baseline 0.5354874553, candidate 0.4727870712. Score 0.062700384028978. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26142

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26140](#phase-26140) · [Earlier phase 23142](../../question_series/browse/probes_overlap.md#phase-23142) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.021157589590063 | 513 | Ordinary brier. N=1999, baseline 0.1824599288, candidate 0.1613023392. |
| Ordinary midpoint, log loss | pass | 0.051486924445451 | 513 | Ordinary log. N=1999, baseline 0.5444949103, candidate 0.4930079859. |
| Sphere midpoint, Brier loss | pass | 0.023739344078628 | 513 | Sphere brier. N=1999, baseline 0.1820714661, candidate 0.158332122. |
| Sphere midpoint, log loss | pass | 0.065320480311042 | 513 | Sphere log. N=1999, baseline 0.5431073938, candidate 0.4777869135. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1999, baseline 0.1824599288, candidate 0.1613023392. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1999, baseline 0.5431073938, candidate 0.4777869135. Score 0.065320480311042. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26143

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23143](../../question_series/browse/probes_enrichment.md#phase-23143) · [Earlier phase 23143](../../question_series/browse/probes_enrichment.md#phase-23143) (four_fail) · Follow [26144](#phase-26144) / [26145](#phase-26145)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.015501661873664 | 737 | Cross-fitted calibration. N=4124, baseline 0.1325841518, candidate 0.1170824899. |
| Evaluation Brier loss | pass | 0.014417739804077 | 1014 | Evaluation. N=4067, baseline 0.1309156221, candidate 0.1164978823. |
| Evaluation squared angular loss | pass | 0.046700244395842 | 1014 | Evaluation angular loss. N=4067, baseline 0.3496013939, candidate 0.3029011495. |
| Weakest evaluation block, Brier loss | pass | 0.012258994298794 | 1000 | Four block gains 0.01626219, 0.0149429, 0.01225899, 0.01422411. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1325841518, candidate 0.1170824899. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01626219, 0.0149429, 0.01225899, 0.01422411. Score 0.012258994298794. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26144 and 26145. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26144

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26143](#phase-26143) · [Earlier phase 23144](../../question_series/browse/probes_compression.md#phase-23144) (four_fail) · Follow [26146](#phase-26146)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.24388934661573 | 1014 | Clue absent 24/1027, present 271/1014; direction +1. |
| Evaluation rate difference | pass | 0.21248273680182 | 1021 | Clue absent 23/1021, present 243/1034; direction +1. |
| Matched evaluation difference | pass | 0.21005471717838 | 2055 | Matched 2055/2055 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21150330487234 | 1021 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 24/1027, present 271/1014; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21150330487234. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26146. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26145

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26143](#phase-26143) · [Earlier phase 23145](../../question_series/browse/probes_sphere.md#phase-23145) (mixed) · Follow [26147](#phase-26147)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25521401000662 | 1026 | Clue absent 41/1026, present 312/1057; direction +1. |
| Evaluation rate difference | pass | 0.26891880005258 | 991 | Clue absent 51/1021, present 316/991; direction +1. |
| Matched evaluation difference | pass | 0.27385803765805 | 2012 | Matched 2012/2012 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.26790971831696 | 991 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 41/1026, present 312/1057; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.26790971831696. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26147. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26146

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26144](#phase-26144) · [Earlier phase 23146](../../question_series/browse/probes_erasure.md#phase-23146) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0026765284115479 | 507 | Ordinary brier. N=2055, baseline 0.1037135046, candidate 0.1010369762. |
| Ordinary midpoint, log loss | pass | 0.0079650987200046 | 507 | Ordinary log. N=2055, baseline 0.3460383452, candidate 0.3380732465. |
| Sphere midpoint, Brier loss | pass | 0.0024850974912664 | 507 | Sphere brier. N=2055, baseline 0.1031676161, candidate 0.1006825187. |
| Sphere midpoint, log loss | pass | 0.0076275583681006 | 507 | Sphere log. N=2055, baseline 0.3418492583, candidate 0.3342217. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2055, baseline 0.1037135046, candidate 0.1010369762. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2055, baseline 0.3418492583, candidate 0.3342217. Score 0.0076275583681006. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26147

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26145](#phase-26145) · [Earlier phase 23147](../../question_series/browse/probes_overlap.md#phase-23147) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0023474238079441 | 511 | Ordinary brier. N=2012, baseline 0.136271721, candidate 0.1339242972. |
| Ordinary midpoint, log loss | pass | 0.0059087895120628 | 511 | Ordinary log. N=2012, baseline 0.4285171871, candidate 0.4226083976. |
| Sphere midpoint, Brier loss | pass | 0.002171682826139 | 511 | Sphere brier. N=2012, baseline 0.1360294162, candidate 0.1338577334. |
| Sphere midpoint, log loss | pass | 0.0054932659838542 | 511 | Sphere log. N=2012, baseline 0.4264525212, candidate 0.4209592552. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2012, baseline 0.136271721, candidate 0.1339242972. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2012, baseline 0.4264525212, candidate 0.4209592552. Score 0.0054932659838542. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26148

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23148](../../question_series/browse/probes_enrichment.md#phase-23148) · [Earlier phase 23148](../../question_series/browse/probes_enrichment.md#phase-23148) (four_fail) · Follow [26149](#phase-26149) / [26150](#phase-26150)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.028469485910067 | 729 | Cross-fitted calibration. N=4124, baseline 0.2001233293, candidate 0.1716538434. |
| Evaluation Brier loss | pass | 0.033615033455434 | 987 | Evaluation. N=4067, baseline 0.2025148734, candidate 0.16889984. |
| Evaluation squared angular loss | pass | 0.081551842582735 | 987 | Evaluation angular loss. N=4067, baseline 0.5118078684, candidate 0.4302560258. |
| Weakest evaluation block, Brier loss | pass | 0.028317131293732 | 987 | Four block gains 0.03789099, 0.03728223, 0.03126812, 0.02831713. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.2001233293, candidate 0.1716538434. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an endpoint probe for zero or seven]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03789099, 0.03728223, 0.03126812, 0.02831713. Score 0.028317131293732. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26149 and 26150. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26149

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26148](#phase-26148) · [Earlier phase 23149](../../question_series/browse/probes_compression.md#phase-23149) (four_fail) · Follow [26151](#phase-26151)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.34384762827574 | 987 | Clue absent 97/987, present 466/1054; direction +1. |
| Evaluation rate difference | pass | 0.3812867781619 | 994 | Clue absent 95/1061, present 468/994; direction +1. |
| Matched evaluation difference | pass | 0.3778939389964 | 2055 | Matched 2055/2055 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.3802807419446 | 994 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 97/987, present 466/1054; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.3802807419446. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26151. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26150

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26148](#phase-26148) · [Earlier phase 23150](../../question_series/browse/probes_sphere.md#phase-23150) (mixed) · Follow [26152](#phase-26152)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.33295716888309 | 1032 | Clue absent 112/1032, present 464/1051; direction +1. |
| Evaluation rate difference | pass | 0.35512251038831 | 997 | Clue absent 116/1015, present 468/997; direction +1. |
| Matched evaluation difference | pass | 0.36441044703576 | 2012 | Matched 2012/2012 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.35411950136123 | 997 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 112/1032, present 464/1051; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.35411950136123. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26152. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26151

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26149](#phase-26149) · [Earlier phase 23151](../../question_series/browse/probes_erasure.md#phase-23151) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.022085991303406 | 487 | Ordinary brier. N=2055, baseline 0.1735800578, candidate 0.1514940665. |
| Ordinary midpoint, log loss | pass | 0.052552072970056 | 487 | Ordinary log. N=2055, baseline 0.5220497, candidate 0.4694976271. |
| Sphere midpoint, Brier loss | pass | 0.024467514305836 | 487 | Sphere brier. N=2055, baseline 0.1729753103, candidate 0.148507796. |
| Sphere midpoint, log loss | pass | 0.066105151835843 | 487 | Sphere log. N=2055, baseline 0.5197503108, candidate 0.4536451589. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2055, baseline 0.1735800578, candidate 0.1514940665. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2055, baseline 0.5197503108, candidate 0.4536451589. Score 0.066105151835843. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26152

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26150](#phase-26150) · [Earlier phase 23152](../../question_series/browse/probes_overlap.md#phase-23152) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.020244449418342 | 505 | Ordinary brier. N=2012, baseline 0.1836214418, candidate 0.1633769924. |
| Ordinary midpoint, log loss | pass | 0.049644389600154 | 505 | Ordinary log. N=2012, baseline 0.5457935689, candidate 0.4961491793. |
| Sphere midpoint, Brier loss | pass | 0.022659808788804 | 505 | Sphere brier. N=2012, baseline 0.1832976506, candidate 0.1606378418. |
| Sphere midpoint, log loss | pass | 0.063279141772785 | 505 | Sphere log. N=2012, baseline 0.5444820399, candidate 0.4812028981. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2012, baseline 0.1836214418, candidate 0.1633769924. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2012, baseline 0.5444820399, candidate 0.4812028981. Score 0.063279141772785. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26153

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23153](../../question_series/browse/probes_enrichment.md#phase-23153) · [Earlier phase 23153](../../question_series/browse/probes_enrichment.md#phase-23153) (four_pass) · Follow [26154](#phase-26154) / [26155](#phase-26155)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.015601196290821 | 749 | Cross-fitted calibration. N=4124, baseline 0.132653838, candidate 0.1170526417. |
| Evaluation Brier loss | pass | 0.014363061817298 | 1013 | Evaluation. N=4067, baseline 0.1314105445, candidate 0.1170474827. |
| Evaluation squared angular loss | pass | 0.046677818927973 | 1013 | Evaluation angular loss. N=4067, baseline 0.3509135386, candidate 0.3042357197. |
| Weakest evaluation block, Brier loss | pass | 0.012207542730056 | 1000 | Four block gains 0.01623007, 0.01482221, 0.01220754, 0.01420776. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.132653838, candidate 0.1170526417. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01623007, 0.01482221, 0.01220754, 0.01420776. Score 0.012207542730056. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26154 and 26155. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26154

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26153](#phase-26153) · [Earlier phase 23154](../../question_series/browse/probes_compression.md#phase-23154) (four_fail) · Follow [26156](#phase-26156)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25270438669915 | 1013 | Clue absent 30/1013, present 297/1052; direction +1. |
| Evaluation rate difference | pass | 0.26032244921716 | 996 | Clue absent 34/1035, present 292/996; direction +1. |
| Matched evaluation difference | pass | 0.25929753527099 | 2031 | Matched 2031/2031 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.2593184331529 | 996 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 30/1013, present 297/1052; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.2593184331529. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26156. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26155

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26153](#phase-26153) · [Earlier phase 23155](../../question_series/browse/probes_sphere.md#phase-23155) (mixed) · Follow [26157](#phase-26157)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.247013474749 | 1019 | Clue absent 35/1040, present 286/1019; direction +1. |
| Evaluation rate difference | pass | 0.21975327228352 | 1007 | Clue absent 40/1007, present 267/1029; direction +1. |
| Matched evaluation difference | pass | 0.22840307929786 | 2036 | Matched 2036/2036 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21876022362414 | 1007 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 35/1040, present 286/1019; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21876022362414. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26157. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26156

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26154](#phase-26154) · [Earlier phase 23156](../../question_series/browse/probes_erasure.md#phase-23156) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.010588769909045 | 498 | Ordinary brier. N=2031, baseline 0.1223248145, candidate 0.1117360446. |
| Ordinary midpoint, log loss | pass | 0.030886327396818 | 498 | Ordinary log. N=2031, baseline 0.3920481816, candidate 0.3611618542. |
| Sphere midpoint, Brier loss | pass | 0.01048083270409 | 498 | Sphere brier. N=2031, baseline 0.121906807, candidate 0.1114259743. |
| Sphere midpoint, log loss | pass | 0.034886446320232 | 498 | Sphere log. N=2031, baseline 0.3886964205, candidate 0.3538099742. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2031, baseline 0.1223248145, candidate 0.1117360446. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2031, baseline 0.3886964205, candidate 0.3538099742. Score 0.034886446320232. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26157

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26155](#phase-26155) · [Earlier phase 23157](../../question_series/browse/probes_overlap.md#phase-23157) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0068955894166752 | 494 | Ordinary brier. N=2036, baseline 0.1183435679, candidate 0.1114479785. |
| Ordinary midpoint, log loss | pass | 0.021190281340369 | 494 | Ordinary log. N=2036, baseline 0.3854149768, candidate 0.3642246955. |
| Sphere midpoint, Brier loss | pass | 0.0070230891566685 | 494 | Sphere brier. N=2036, baseline 0.1179861424, candidate 0.1109630532. |
| Sphere midpoint, log loss | pass | 0.025553233531542 | 494 | Sphere log. N=2036, baseline 0.3827870191, candidate 0.3572337856. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2036, baseline 0.1183435679, candidate 0.1114479785. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2036, baseline 0.3827870191, candidate 0.3572337856. Score 0.025553233531542. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26158

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23158](../../question_series/browse/probes_enrichment.md#phase-23158) · [Earlier phase 23158](../../question_series/browse/probes_enrichment.md#phase-23158) (four_fail) · Follow [26159](#phase-26159) / [26160](#phase-26160)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.028107557342811 | 735 | Cross-fitted calibration. N=4124, baseline 0.2000963077, candidate 0.1719887503. |
| Evaluation Brier loss | pass | 0.02882888291666 | 1006 | Evaluation. N=4067, baseline 0.2024651012, candidate 0.1736362183. |
| Evaluation squared angular loss | pass | 0.069468612162674 | 1006 | Evaluation angular loss. N=4067, baseline 0.511721065, candidate 0.4422524528. |
| Weakest evaluation block, Brier loss | pass | 0.023954204278641 | 1000 | Four block gains 0.0374957, 0.02402413, 0.0239542, 0.02982712. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.2000963077, candidate 0.1719887503. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a divisibility-by-three probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0374957, 0.02402413, 0.0239542, 0.02982712. Score 0.023954204278641. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26159 and 26160. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26159

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26158](#phase-26158) · [Earlier phase 23159](../../question_series/browse/probes_compression.md#phase-23159) (four_fail) · Follow [26161](#phase-26161)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.33678061940461 | 1032 | Clue absent 109/1032, present 457/1033; direction +1. |
| Evaluation rate difference | pass | 0.35673848958535 | 1015 | Clue absent 91/1016, present 453/1015; direction +1. |
| Matched evaluation difference | pass | 0.35293451799476 | 2031 | Matched 2031/2031 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.35575326791048 | 1015 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 109/1032, present 457/1033; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.35575326791048. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26161. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26160

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26158](#phase-26158) · [Earlier phase 23160](../../question_series/browse/probes_sphere.md#phase-23160) (mixed) · Follow [26162](#phase-26162)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.33439439337385 | 1006 | Clue absent 121/1053, present 452/1006; direction +1. |
| Evaluation rate difference | pass | 0.32118430351784 | 994 | Clue absent 131/994, present 472/1042; direction +1. |
| Matched evaluation difference | pass | 0.33193014618534 | 2036 | Matched 2036/2036 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.32017826730054 | 994 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 121/1053, present 452/1006; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.32017826730054. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26162. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26161

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26159](#phase-26159) · [Earlier phase 23161](../../question_series/browse/probes_erasure.md#phase-23161) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.02078538316238 | 498 | Ordinary brier. N=2031, baseline 0.1732141617, candidate 0.1524287785. |
| Ordinary midpoint, log loss | pass | 0.050627339042856 | 498 | Ordinary log. N=2031, baseline 0.5220947525, candidate 0.4714674135. |
| Sphere midpoint, Brier loss | pass | 0.023101392415097 | 498 | Sphere brier. N=2031, baseline 0.1726762689, candidate 0.1495748765. |
| Sphere midpoint, log loss | pass | 0.064104475195557 | 498 | Sphere log. N=2031, baseline 0.520097363, candidate 0.4559928878. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2031, baseline 0.1732141617, candidate 0.1524287785. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2031, baseline 0.520097363, candidate 0.4559928878. Score 0.064104475195557. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26162

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26160](#phase-26160) · [Earlier phase 23162](../../question_series/browse/probes_overlap.md#phase-23162) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.020697929757244 | 494 | Ordinary brier. N=2036, baseline 0.1888058827, candidate 0.1681079529. |
| Ordinary midpoint, log loss | pass | 0.050970418437423 | 494 | Ordinary log. N=2036, baseline 0.5584984417, candidate 0.5075280232. |
| Sphere midpoint, Brier loss | pass | 0.023188581497803 | 494 | Sphere brier. N=2036, baseline 0.1886019781, candidate 0.1654133966. |
| Sphere midpoint, log loss | pass | 0.064445465274958 | 494 | Sphere log. N=2036, baseline 0.5576330189, candidate 0.4931875536. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2036, baseline 0.1888058827, candidate 0.1681079529. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2036, baseline 0.5576330189, candidate 0.4931875536. Score 0.064445465274958. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26163

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23163](../../question_series/browse/probes_enrichment.md#phase-23163) · [Earlier phase 23163](../../question_series/browse/probes_enrichment.md#phase-23163) (four_fail) · Follow [26164](#phase-26164) / [26165](#phase-26165)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.015729117370725 | 736 | Cross-fitted calibration. N=4124, baseline 0.1327303657, candidate 0.1170012483. |
| Evaluation Brier loss | pass | 0.014461489321404 | 1005 | Evaluation. N=4067, baseline 0.1313937976, candidate 0.1169323082. |
| Evaluation squared angular loss | pass | 0.047214967092045 | 1005 | Evaluation angular loss. N=4067, baseline 0.3509160381, candidate 0.303701071. |
| Weakest evaluation block, Brier loss | pass | 0.012107654715928 | 1000 | Four block gains 0.016306, 0.0150578, 0.01210765, 0.01438535. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1327303657, candidate 0.1170012483. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.016306, 0.0150578, 0.01210765, 0.01438535. Score 0.012107654715928. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26164 and 26165. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26164

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26163](#phase-26163) · [Earlier phase 23164](../../question_series/browse/probes_compression.md#phase-23164) (four_fail) · Follow [26166](#phase-26166)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.27043984005816 | 1048 | Clue absent 20/1048, present 304/1050; direction +1. |
| Evaluation rate difference | pass | 0.26055911823647 | 998 | Clue absent 19/1000, present 279/998; direction +1. |
| Matched evaluation difference | pass | 0.26074639048874 | 1998 | Matched 1998/1998 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.25955711422846 | 998 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 20/1048, present 304/1050; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.25955711422846. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26166. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26165

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26163](#phase-26163) · [Earlier phase 23165](../../question_series/browse/probes_sphere.md#phase-23165) (mixed) · Follow [26167](#phase-26167)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.22848538892219 | 1005 | Clue absent 45/1005, present 279/1021; direction +1. |
| Evaluation rate difference | pass | 0.21985564424642 | 1027 | Clue absent 55/1042, present 280/1027; direction +1. |
| Matched evaluation difference | pass | 0.22094357017 | 2069 | Matched 2069/2069 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21888193441195 | 1027 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 45/1005, present 279/1021; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21888193441195. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26167. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26166

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26164](#phase-26164) · [Earlier phase 23166](../../question_series/browse/probes_erasure.md#phase-23166) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0027771337928306 | 522 | Ordinary brier. N=1998, baseline 0.1138956477, candidate 0.1111185139. |
| Ordinary midpoint, log loss | pass | 0.0077319596287681 | 522 | Ordinary log. N=1998, baseline 0.3684174318, candidate 0.3606854721. |
| Sphere midpoint, Brier loss | pass | 0.0025563216071856 | 522 | Sphere brier. N=1998, baseline 0.1132213287, candidate 0.1106650071. |
| Sphere midpoint, log loss | pass | 0.0071692710818019 | 522 | Sphere log. N=1998, baseline 0.362946381, candidate 0.3557771099. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1998, baseline 0.1138956477, candidate 0.1111185139. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1998, baseline 0.362946381, candidate 0.3557771099. Score 0.0071692710818019. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26167

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26165](#phase-26165) · [Earlier phase 23167](../../question_series/browse/probes_overlap.md#phase-23167) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0020300449273392 | 496 | Ordinary brier. N=2069, baseline 0.1264156017, candidate 0.1243855568. |
| Ordinary midpoint, log loss | pass | 0.0052309940555074 | 496 | Ordinary log. N=2069, baseline 0.4073055819, candidate 0.4020745878. |
| Sphere midpoint, Brier loss | pass | 0.0018664607898044 | 496 | Sphere brier. N=2069, baseline 0.1262076578, candidate 0.124341197. |
| Sphere midpoint, log loss | pass | 0.004788039944871 | 496 | Sphere log. N=2069, baseline 0.4057232165, candidate 0.4009351766. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2069, baseline 0.1264156017, candidate 0.1243855568. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2069, baseline 0.4057232165, candidate 0.4009351766. Score 0.004788039944871. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26168

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23168](../../question_series/browse/probes_enrichment.md#phase-23168) · [Earlier phase 23168](../../question_series/browse/probes_enrichment.md#phase-23168) (four_fail) · Follow [26169](#phase-26169) / [26170](#phase-26170)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.027964864991224 | 736 | Cross-fitted calibration. N=4124, baseline 0.1955454197, candidate 0.1675805547. |
| Evaluation Brier loss | pass | 0.028355162229507 | 1005 | Evaluation. N=4067, baseline 0.1983949481, candidate 0.1700397859. |
| Evaluation squared angular loss | pass | 0.078389709751887 | 1005 | Evaluation angular loss. N=4067, baseline 0.5021821578, candidate 0.4237924481. |
| Weakest evaluation block, Brier loss | pass | 0.026803739546072 | 1000 | Four block gains 0.03016423, 0.02680374, 0.02774042, 0.02870234. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1955454197, candidate 0.1675805547. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03016423, 0.02680374, 0.02774042, 0.02870234. Score 0.026803739546072. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26169 and 26170. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26169

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26168](#phase-26168) · [Earlier phase 23169](../../question_series/browse/probes_compression.md#phase-23169) (four_fail) · Follow [26171](#phase-26171)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.41809523809524 | 1048 | Clue absent 0/1048, present 439/1050; direction +1. |
| Evaluation rate difference | pass | 0.43386773547094 | 998 | Clue absent 0/1000, present 433/998; direction +1. |
| Matched evaluation difference | pass | 0.43331637272312 | 1998 | Matched 1998/1998 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.43286573146293 | 998 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/1048, present 439/1050; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.43286573146293. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26171. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26170

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26168](#phase-26168) · [Earlier phase 23170](../../question_series/browse/probes_sphere.md#phase-23170) (four_pass) · Follow [26172](#phase-26172)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.21963054463237 | 1005 | Clue absent 236/1005, present 464/1021; direction +1. |
| Evaluation rate difference | pass | 0.20414452769466 | 1027 | Clue absent 254/1042, present 460/1027; direction +1. |
| Matched evaluation difference | pass | 0.20426707217209 | 2069 | Matched 2069/2069 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.20317081786019 | 1027 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 236/1005, present 464/1021; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.20317081786019. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26172. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26171

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26169](#phase-26169) · [Earlier phase 23171](../../question_series/browse/probes_erasure.md#phase-23171) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00086164600900598 | 499 | Ordinary brier. N=1998, baseline 0.1354044961, candidate 0.1345428501. |
| Ordinary midpoint, log loss | pass | 0.0018253837281677 | 499 | Ordinary log. N=1998, baseline 0.413155135, candidate 0.4113297513. |
| Sphere midpoint, Brier loss | pass | 0.00072018185561296 | 499 | Sphere brier. N=1998, baseline 0.1323321228, candidate 0.1316119409. |
| Sphere midpoint, log loss | pass | 0.00074084667780011 | 499 | Sphere log. N=1998, baseline 0.3903289678, candidate 0.3895881211. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1998, baseline 0.1354044961, candidate 0.1345428501. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a central-band probe for counts two through five]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1998, baseline 0.3903289678, candidate 0.3895881211. Score 0.00074084667780011. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26172

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26170](#phase-26170) · [Earlier phase 23172](../../question_series/browse/probes_overlap.md#phase-23172) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 7.5156696486278e-05 | 493 | Ordinary brier. N=2069, baseline 0.217815653, candidate 0.2177404963. |
| Ordinary midpoint, log loss | pass | 0.00014557087868672 | 493 | Ordinary log. N=2069, baseline 0.6261501557, candidate 0.6260045849. |
| Sphere midpoint, Brier loss | pass | 7.4209066402459e-05 | 493 | Sphere brier. N=2069, baseline 0.2177728172, candidate 0.2176986081. |
| Sphere midpoint, log loss | pass | 0.00014331618689611 | 493 | Sphere log. N=2069, baseline 0.6260356958, candidate 0.6258923797. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2069, baseline 0.217815653, candidate 0.2177404963. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a central-band probe for counts two through five]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2069, baseline 0.6260356958, candidate 0.6258923797. Score 0.00014331618689611. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
