# Fault-tolerant follow-up questions · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25923

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22923](../../question_series/browse/probes_enrichment.md#phase-22923) · [Earlier phase 22923](../../question_series/browse/probes_enrichment.md#phase-22923) (four_pass) · Follow [25924](#phase-25924) / [25925](#phase-25925)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.019912527328286 | 375 | Cross-fitted calibration. N=4124, baseline 0.1234148317, candidate 0.1035023043. |
| Evaluation Brier loss | pass | 0.019092275374978 | 511 | Evaluation. N=4067, baseline 0.1246943162, candidate 0.1056020408. |
| Evaluation squared angular loss | pass | 0.053931856143124 | 511 | Evaluation angular loss. N=4067, baseline 0.3296799531, candidate 0.275748097. |
| Weakest evaluation block, Brier loss | pass | 0.017272826662174 | 511 | Four block gains 0.01903812, 0.02010712, 0.01727283, 0.01990605. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1234148317, candidate 0.1035023043. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01903812, 0.02010712, 0.01727283, 0.01990605. Score 0.017272826662174. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25924 and 25925. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25924

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25923](#phase-25923) · [Earlier phase 22924](../../question_series/browse/probes_compression.md#phase-22924) (four_fail) · Follow [25926](#phase-25926)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.47763992914886 | 511 | Clue absent 41/511, present 294/527; direction +1. |
| Evaluation rate difference | pass | 0.47497068179055 | 497 | Clue absent 34/513, present 269/497; direction +1. |
| Matched evaluation difference | pass | 0.47493435251845 | 1010 | Matched 1010/1010 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.47295860935594 | 497 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 41/511, present 294/527; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.47295860935594. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25926. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25925

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25923](#phase-25923) · [Earlier phase 22925](../../question_series/browse/probes_sphere.md#phase-22925) (four_fail) · Follow [25927](#phase-25927)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.17161196346848 | 1542 | Clue absent 24/1542, present 289/1544; direction +1. |
| Evaluation rate difference | pass | 0.16362968644599 | 1528 | Clue absent 40/1529, present 290/1528; direction +1. |
| Matched evaluation difference | pass | 0.16179324298002 | 3057 | Matched 3057/3057 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.16297523618421 | 1528 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 24/1542, present 289/1544; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.16297523618421. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25927. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25926

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25924](#phase-25924) · [Earlier phase 22926](../../question_series/browse/probes_erasure.md#phase-22926) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0021143854200576 | 248 | Ordinary brier. N=1010, baseline 0.167979417, candidate 0.1658650315. |
| Ordinary midpoint, log loss | pass | 0.0049472079202321 | 248 | Ordinary log. N=1010, baseline 0.5103295986, candidate 0.5053823907. |
| Sphere midpoint, Brier loss | pass | 0.0024798964990621 | 248 | Sphere brier. N=1010, baseline 0.1661404006, candidate 0.1636605041. |
| Sphere midpoint, log loss | pass | 0.0064932194226828 | 248 | Sphere log. N=1010, baseline 0.5042520166, candidate 0.4977587972. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1010, baseline 0.167979417, candidate 0.1658650315. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an endpoint probe for zero or seven]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1010, baseline 0.5042520166, candidate 0.4977587972. Score 0.0064932194226828. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25927

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25925](#phase-25925) · [Earlier phase 22927](../../question_series/browse/probes_overlap.md#phase-22927) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00098791113450412 | 752 | Ordinary brier. N=3057, baseline 0.09115921753, candidate 0.0901713064. |
| Ordinary midpoint, log loss | pass | 0.0038413246438106 | 752 | Ordinary log. N=3057, baseline 0.3132915895, candidate 0.3094502648. |
| Sphere midpoint, Brier loss | pass | 0.00091211993414961 | 752 | Sphere brier. N=3057, baseline 0.09103856414, candidate 0.09012644421. |
| Sphere midpoint, log loss | pass | 0.0037959460582103 | 752 | Sphere log. N=3057, baseline 0.3114034542, candidate 0.3076075081. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3057, baseline 0.09115921753, candidate 0.0901713064. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an endpoint probe for zero or seven]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3057, baseline 0.3114034542, candidate 0.3076075081. Score 0.0037959460582103. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25928

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22928](../../question_series/browse/probes_enrichment.md#phase-22928) · [Earlier phase 22928](../../question_series/browse/probes_enrichment.md#phase-22928) (four_pass) · Follow [25929](#phase-25929) / [25930](#phase-25930)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.030386741358132 | 370 | Cross-fitted calibration. N=4124, baseline 0.1863968628, candidate 0.1560101215. |
| Evaluation Brier loss | pass | 0.034979081656266 | 507 | Evaluation. N=4067, baseline 0.1910410564, candidate 0.1560619747. |
| Evaluation squared angular loss | pass | 0.085545375781622 | 507 | Evaluation angular loss. N=4067, baseline 0.4834435957, candidate 0.3978982199. |
| Weakest evaluation block, Brier loss | pass | 0.028459917562239 | 507 | Four block gains 0.03639793, 0.04126523, 0.03414328, 0.02845992. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1863968628, candidate 0.1560101215. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an endpoint probe for zero or seven]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03639793, 0.04126523, 0.03414328, 0.02845992. Score 0.028459917562239. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25929 and 25930. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25929

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25928](#phase-25928) · [Earlier phase 22929](../../question_series/browse/probes_compression.md#phase-22929) (four_fail) · Follow [25931](#phase-25931)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.48674489352455 | 507 | Clue absent 117/507, present 381/531; direction +1. |
| Evaluation rate difference | pass | 0.49783232175015 | 493 | Clue absent 117/517, present 357/493; direction +1. |
| Matched evaluation difference | pass | 0.49481103174271 | 1010 | Matched 1010/1010 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.49580392418423 | 493 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 117/507, present 381/531; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.49580392418423. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25931. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25930

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25928](#phase-25928) · [Earlier phase 22930](../../question_series/browse/probes_sphere.md#phase-22930) (four_fail) · Follow [25932](#phase-25932)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.28794632352447 | 1512 | Clue absent 92/1512, present 549/1574; direction +1. |
| Evaluation rate difference | pass | 0.32622029286858 | 1498 | Clue absent 94/1559, present 579/1498; direction +1. |
| Matched evaluation difference | pass | 0.32724991887922 | 3057 | Matched 3057/3057 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.32555273612625 | 1498 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 92/1512, present 549/1574; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.32555273612625. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25932. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25931

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25929](#phase-25929) · [Earlier phase 22931](../../question_series/browse/probes_erasure.md#phase-22931) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.041307413706962 | 248 | Ordinary brier. N=1010, baseline 0.2033947907, candidate 0.162087377. |
| Ordinary midpoint, log loss | pass | 0.093816830194341 | 248 | Ordinary log. N=1010, baseline 0.5981271604, candidate 0.5043103302. |
| Sphere midpoint, Brier loss | pass | 0.053628488828467 | 248 | Sphere brier. N=1010, baseline 0.2023586274, candidate 0.1487301385. |
| Sphere midpoint, log loss | pass | 0.13092768234621 | 248 | Sphere log. N=1010, baseline 0.5958975684, candidate 0.4649698861. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1010, baseline 0.2033947907, candidate 0.162087377. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1010, baseline 0.5958975684, candidate 0.4649698861. Score 0.13092768234621. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25932

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25930](#phase-25930) · [Earlier phase 22932](../../question_series/browse/probes_overlap.md#phase-22932) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.017395406843399 | 752 | Ordinary brier. N=3057, baseline 0.153629276, candidate 0.1362338691. |
| Ordinary midpoint, log loss | pass | 0.044630784382024 | 752 | Ordinary log. N=3057, baseline 0.4711915822, candidate 0.4265607978. |
| Sphere midpoint, Brier loss | pass | 0.017986305813803 | 752 | Sphere brier. N=3057, baseline 0.153270647, candidate 0.1352843412. |
| Sphere midpoint, log loss | pass | 0.052657995350383 | 752 | Sphere log. N=3057, baseline 0.4690217328, candidate 0.4163637375. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3057, baseline 0.153629276, candidate 0.1362338691. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3057, baseline 0.4690217328, candidate 0.4163637375. Score 0.052657995350383. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25933

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22933](../../question_series/browse/probes_enrichment.md#phase-22933) · [Earlier phase 22933](../../question_series/browse/probes_enrichment.md#phase-22933) (four_pass) · Follow [25934](#phase-25934) / [25935](#phase-25935)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.01698618983155 | 394 | Cross-fitted calibration. N=4124, baseline 0.1300361854, candidate 0.1130499956. |
| Evaluation Brier loss | pass | 0.016216143743515 | 537 | Evaluation. N=4067, baseline 0.1286695221, candidate 0.1124533783. |
| Evaluation squared angular loss | pass | 0.048987859968989 | 537 | Evaluation angular loss. N=4067, baseline 0.3420601724, candidate 0.2930723124. |
| Weakest evaluation block, Brier loss | pass | 0.014289352128645 | 537 | Four block gains 0.0170802, 0.0168981, 0.01428935, 0.01658011. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1300361854, candidate 0.1130499956. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0170802, 0.0168981, 0.01428935, 0.01658011. Score 0.014289352128645. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25934 and 25935. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25934

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25933](#phase-25933) · [Earlier phase 22934](../../question_series/browse/probes_compression.md#phase-22934) (mixed) · Follow [25936](#phase-25936)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.37657693009359 | 537 | Clue absent 30/541, present 232/537; direction +1. |
| Evaluation rate difference | pass | 0.39794916270231 | 483 | Clue absent 24/483, present 218/487; direction +1. |
| Matched evaluation difference | pass | 0.40129237962079 | 970 | Matched 970/970 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.39587876932757 | 483 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 30/541, present 232/537; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.39587876932757. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25936. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25935

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25933](#phase-25933) · [Earlier phase 22935](../../question_series/browse/probes_sphere.md#phase-22935) (four_fail) · Follow [25937](#phase-25937)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.20566541117389 | 1512 | Clue absent 35/1512, present 351/1534; direction +1. |
| Evaluation rate difference | pass | 0.18964467403082 | 1538 | Clue absent 50/1559, present 341/1538; direction +1. |
| Matched evaluation difference | pass | 0.19033146436507 | 3097 | Matched 3097/3097 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.1889944789723 | 1538 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 35/1512, present 351/1534; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.1889944789723. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25937. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25936

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25934](#phase-25934) · [Earlier phase 22936](../../question_series/browse/probes_erasure.md#phase-22936) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.012101874591136 | 263 | Ordinary brier. N=970, baseline 0.1587060202, candidate 0.1466041456. |
| Ordinary midpoint, log loss | pass | 0.027817677763843 | 263 | Ordinary log. N=970, baseline 0.4819958844, candidate 0.4541782066. |
| Sphere midpoint, Brier loss | pass | 0.013135657364397 | 263 | Sphere brier. N=970, baseline 0.1578003715, candidate 0.1446647141. |
| Sphere midpoint, log loss | pass | 0.035596606216224 | 263 | Sphere log. N=970, baseline 0.4776079021, candidate 0.4420112959. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=970, baseline 0.1587060202, candidate 0.1466041456. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=970, baseline 0.4776079021, candidate 0.4420112959. Score 0.035596606216224. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25937

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25935](#phase-25935) · [Earlier phase 22937](../../question_series/browse/probes_overlap.md#phase-22937) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0075585853384396 | 746 | Ordinary brier. N=3097, baseline 0.1032079842, candidate 0.09564939886. |
| Ordinary midpoint, log loss | pass | 0.026430950926102 | 746 | Ordinary log. N=3097, baseline 0.3456669405, candidate 0.3192359896. |
| Sphere midpoint, Brier loss | pass | 0.0073923434472255 | 746 | Sphere brier. N=3097, baseline 0.1029713959, candidate 0.09557905246. |
| Sphere midpoint, log loss | pass | 0.029523012961073 | 746 | Sphere log. N=3097, baseline 0.343304503, candidate 0.3137814901. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3097, baseline 0.1032079842, candidate 0.09564939886. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3097, baseline 0.343304503, candidate 0.3137814901. Score 0.029523012961073. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25938

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22938](../../question_series/browse/probes_enrichment.md#phase-22938) · [Earlier phase 22938](../../question_series/browse/probes_enrichment.md#phase-22938) (four_pass) · Follow [25939](#phase-25939) / [25940](#phase-25940)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.030402117252323 | 382 | Cross-fitted calibration. N=4124, baseline 0.1873493162, candidate 0.1569471989. |
| Evaluation Brier loss | pass | 0.030299191881256 | 531 | Evaluation. N=4067, baseline 0.1894018903, candidate 0.1591026984. |
| Evaluation squared angular loss | pass | 0.073537947381044 | 531 | Evaluation angular loss. N=4067, baseline 0.4802552557, candidate 0.4067173084. |
| Weakest evaluation block, Brier loss | pass | 0.027229956915964 | 531 | Four block gains 0.03769053, 0.02722996, 0.02725297, 0.02911928. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1873493162, candidate 0.1569471989. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a divisibility-by-three probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03769053, 0.02722996, 0.02725297, 0.02911928. Score 0.027229956915964. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25939 and 25940. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25939

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25938](#phase-25938) · [Earlier phase 22939](../../question_series/browse/probes_compression.md#phase-22939) (four_fail) · Follow [25941](#phase-25941)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.49082308224625 | 531 | Clue absent 124/547, present 381/531; direction +1. |
| Evaluation rate difference | pass | 0.48095134822526 | 477 | Clue absent 116/477, present 357/493; direction +1. |
| Matched evaluation difference | pass | 0.48815300454646 | 970 | Matched 970/970 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.47885491216656 | 477 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 124/547, present 381/531; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.47885491216656. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25941. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25940

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25938](#phase-25938) · [Earlier phase 22940](../../question_series/browse/probes_sphere.md#phase-22940) (four_fail) · Follow [25942](#phase-25942)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.28121194979183 | 1508 | Clue absent 106/1538, present 528/1508; direction +1. |
| Evaluation rate difference | pass | 0.29402588909298 | 1533 | Clue absent 106/1533, present 568/1564; direction +1. |
| Matched evaluation difference | pass | 0.29543615821547 | 3097 | Matched 3097/3097 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.29337357337217 | 1533 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 106/1538, present 528/1508; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.29337357337217. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25942. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25941

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25939](#phase-25939) · [Earlier phase 22941](../../question_series/browse/probes_erasure.md#phase-22941) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.041421374731697 | 263 | Ordinary brier. N=970, baseline 0.2061873857, candidate 0.164766011. |
| Ordinary midpoint, log loss | pass | 0.093806472803593 | 263 | Ordinary log. N=970, baseline 0.6037907814, candidate 0.5099843086. |
| Sphere midpoint, Brier loss | pass | 0.053246245983249 | 263 | Sphere brier. N=970, baseline 0.2052557894, candidate 0.1520095434. |
| Sphere midpoint, log loss | pass | 0.12939113116509 | 263 | Sphere log. N=970, baseline 0.6017871985, candidate 0.4723960673. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=970, baseline 0.2061873857, candidate 0.164766011. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=970, baseline 0.6017871985, candidate 0.4723960673. Score 0.12939113116509. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25942

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25940](#phase-25940) · [Earlier phase 22942](../../question_series/browse/probes_overlap.md#phase-22942) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.016442510389138 | 746 | Ordinary brier. N=3097, baseline 0.1546104841, candidate 0.1381679737. |
| Ordinary midpoint, log loss | pass | 0.043575404171652 | 746 | Ordinary log. N=3097, baseline 0.4756905953, candidate 0.4321151912. |
| Sphere midpoint, Brier loss | pass | 0.017206606879917 | 746 | Sphere brier. N=3097, baseline 0.154339674, candidate 0.1371330672. |
| Sphere midpoint, log loss | pass | 0.052163682671539 | 746 | Sphere log. N=3097, baseline 0.4740907128, candidate 0.4219270301. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3097, baseline 0.1546104841, candidate 0.1381679737. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3097, baseline 0.4740907128, candidate 0.4219270301. Score 0.052163682671539. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25943

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22943](../../question_series/browse/probes_enrichment.md#phase-22943) · [Earlier phase 22943](../../question_series/browse/probes_enrichment.md#phase-22943) (four_pass) · Follow [25944](#phase-25944) / [25945](#phase-25945)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.017741998526519 | 360 | Cross-fitted calibration. N=4124, baseline 0.1271387304, candidate 0.1093967319. |
| Evaluation Brier loss | pass | 0.016917973050927 | 512 | Evaluation. N=4067, baseline 0.1238220029, candidate 0.1069040299. |
| Evaluation squared angular loss | pass | 0.050691618333053 | 512 | Evaluation angular loss. N=4067, baseline 0.3312450336, candidate 0.2805534153. |
| Weakest evaluation block, Brier loss | pass | 0.013726679167535 | 512 | Four block gains 0.01878081, 0.01843667, 0.01372668, 0.01674305. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1271387304, candidate 0.1093967319. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01878081, 0.01843667, 0.01372668, 0.01674305. Score 0.013726679167535. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25944 and 25945. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25944

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25943](#phase-25943) · [Earlier phase 22944](../../question_series/browse/probes_compression.md#phase-22944) (four_fail) · Follow [25946](#phase-25946)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.4140625 | 512 | Clue absent 41/512, present 253/512; direction +1. |
| Evaluation rate difference | pass | 0.416015625 | 512 | Clue absent 51/512, present 264/512; direction +1. |
| Matched evaluation difference | pass | 0.42114580702671 | 1024 | Matched 1024/1024 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.4140625 | 512 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 41/512, present 253/512; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.4140625. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25946. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25945

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25943](#phase-25943) · [Earlier phase 22945](../../question_series/browse/probes_sphere.md#phase-22945) (four_fail) · Follow [25947](#phase-25947)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.19609984769518 | 1541 | Clue absent 24/1541, present 330/1559; direction +1. |
| Evaluation rate difference | pass | 0.17994418741279 | 1513 | Clue absent 23/1530, present 295/1513; direction +1. |
| Matched evaluation difference | pass | 0.18001472819122 | 3043 | Matched 3043/3043 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.17928324888008 | 1513 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 24/1541, present 330/1559; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.17928324888008. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25947. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25946

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25944](#phase-25944) · [Earlier phase 22946](../../question_series/browse/probes_erasure.md#phase-22946) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0066240250505737 | 243 | Ordinary brier. N=1024, baseline 0.1810903285, candidate 0.1744663035. |
| Ordinary midpoint, log loss | pass | 0.013318055176893 | 243 | Ordinary log. N=1024, baseline 0.5381610564, candidate 0.5248430013. |
| Sphere midpoint, Brier loss | pass | 0.0066396356649828 | 243 | Sphere brier. N=1024, baseline 0.1804300692, candidate 0.1737904335. |
| Sphere midpoint, log loss | pass | 0.013337330272986 | 243 | Sphere log. N=1024, baseline 0.5354813088, candidate 0.5221439785. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1024, baseline 0.1810903285, candidate 0.1744663035. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1024, baseline 0.5354813088, candidate 0.5221439785. Score 0.013337330272986. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25947

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25945](#phase-25945) · [Earlier phase 22947](../../question_series/browse/probes_overlap.md#phase-22947) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.001629295136605 | 746 | Ordinary brier. N=3043, baseline 0.0872528411, candidate 0.08562354597. |
| Ordinary midpoint, log loss | pass | 0.0058961660975375 | 746 | Ordinary log. N=3043, baseline 0.3010520226, candidate 0.2951558565. |
| Sphere midpoint, Brier loss | pass | 0.0015229098329808 | 746 | Sphere brier. N=3043, baseline 0.08687616456, candidate 0.08535325473. |
| Sphere midpoint, log loss | pass | 0.0059175135176356 | 746 | Sphere log. N=3043, baseline 0.2971843065, candidate 0.2912667929. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3043, baseline 0.0872528411, candidate 0.08562354597. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an endpoint probe for zero or seven]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3043, baseline 0.2971843065, candidate 0.2912667929. Score 0.0059175135176356. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25948

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22948](../../question_series/browse/probes_enrichment.md#phase-22948) · [Earlier phase 22948](../../question_series/browse/probes_enrichment.md#phase-22948) (four_pass) · Follow [25949](#phase-25949) / [25950](#phase-25950)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.030451356345371 | 364 | Cross-fitted calibration. N=4124, baseline 0.1894057936, candidate 0.1589544373. |
| Evaluation Brier loss | pass | 0.03463560824733 | 507 | Evaluation. N=4067, baseline 0.189269626, candidate 0.1546340178. |
| Evaluation squared angular loss | pass | 0.085904626206979 | 507 | Evaluation angular loss. N=4067, baseline 0.4827812747, candidate 0.3968766485. |
| Weakest evaluation block, Brier loss | pass | 0.026892086851221 | 507 | Four block gains 0.03665461, 0.04031291, 0.03510169, 0.02689209. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1894057936, candidate 0.1589544373. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an endpoint probe for zero or seven]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03665461, 0.04031291, 0.03510169, 0.02689209. Score 0.026892086851221. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25949 and 25950. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25949

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25948](#phase-25948) · [Earlier phase 22949](../../question_series/browse/probes_compression.md#phase-22949) (four_fail) · Follow [25951](#phase-25951)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.48356280925839 | 507 | Clue absent 112/517, present 355/507; direction +1. |
| Evaluation rate difference | pass | 0.50041011906806 | 507 | Clue absent 116/507, present 377/517; direction +1. |
| Matched evaluation difference | pass | 0.50710085223193 | 1024 | Matched 1024/1024 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.49843773248029 | 507 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 112/517, present 355/507; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.49843773248029. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25951. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25950

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25948](#phase-25948) · [Earlier phase 22950](../../question_series/browse/probes_sphere.md#phase-22950) (four_fail) · Follow [25952](#phase-25952)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.29524422172189 | 1502 | Clue absent 97/1502, present 575/1598; direction +1. |
| Evaluation rate difference | pass | 0.31869204300071 | 1474 | Clue absent 95/1569, present 559/1474; direction +1. |
| Matched evaluation difference | pass | 0.31861700122525 | 3043 | Matched 3043/3043 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.31801361694915 | 1474 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 97/1502, present 575/1598; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.31801361694915. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25952. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25951

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25949](#phase-25949) · [Earlier phase 22951](../../question_series/browse/probes_erasure.md#phase-22951) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.035523040780641 | 250 | Ordinary brier. N=1024, baseline 0.2043683479, candidate 0.1688453071. |
| Ordinary midpoint, log loss | pass | 0.081417502954797 | 250 | Ordinary log. N=1024, baseline 0.5998439448, candidate 0.5184264419. |
| Sphere midpoint, Brier loss | pass | 0.046236662623529 | 250 | Sphere brier. N=1024, baseline 0.2034154724, candidate 0.1571788098. |
| Sphere midpoint, log loss | pass | 0.11419438477003 | 250 | Sphere log. N=1024, baseline 0.5977759538, candidate 0.483581569. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1024, baseline 0.2043683479, candidate 0.1688453071. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1024, baseline 0.5977759538, candidate 0.483581569. Score 0.11419438477003. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25952

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25950](#phase-25950) · [Earlier phase 22952](../../question_series/browse/probes_overlap.md#phase-22952) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.018499039388824 | 746 | Ordinary brier. N=3043, baseline 0.1506871561, candidate 0.1321881167. |
| Ordinary midpoint, log loss | pass | 0.047460709254993 | 746 | Ordinary log. N=3043, baseline 0.4654569308, candidate 0.4179962216. |
| Sphere midpoint, Brier loss | pass | 0.019286121293825 | 746 | Sphere brier. N=3043, baseline 0.1501922847, candidate 0.1309061634. |
| Sphere midpoint, log loss | pass | 0.056265324488228 | 746 | Sphere log. N=3043, baseline 0.4629172858, candidate 0.4066519613. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3043, baseline 0.1506871561, candidate 0.1321881167. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3043, baseline 0.4629172858, candidate 0.4066519613. Score 0.056265324488228. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25953

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22953](../../question_series/browse/probes_enrichment.md#phase-22953) · [Earlier phase 22953](../../question_series/browse/probes_enrichment.md#phase-22953) (four_pass) · Follow [25954](#phase-25954) / [25955](#phase-25955)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.016318532433838 | 371 | Cross-fitted calibration. N=4124, baseline 0.1316762562, candidate 0.1153577237. |
| Evaluation Brier loss | pass | 0.014477182072525 | 508 | Evaluation. N=4067, baseline 0.1298651265, candidate 0.1153879444. |
| Evaluation squared angular loss | pass | 0.046896886083775 | 508 | Evaluation angular loss. N=4067, baseline 0.3466491627, candidate 0.2997522766. |
| Weakest evaluation block, Brier loss | pass | 0.012115268364585 | 508 | Four block gains 0.01683144, 0.01426347, 0.01211527, 0.01469635. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1316762562, candidate 0.1153577237. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01683144, 0.01426347, 0.01211527, 0.01469635. Score 0.012115268364585. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25954 and 25955. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25954

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25953](#phase-25953) · [Earlier phase 22954](../../question_series/browse/probes_compression.md#phase-22954) (mixed) · Follow [25956](#phase-25956)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.32777973284066 | 508 | Clue absent 28/537, present 193/508; direction +1. |
| Evaluation rate difference | pass | 0.29623306750712 | 487 | Clue absent 36/487, present 191/516; direction +1. |
| Matched evaluation difference | pass | 0.31034668918084 | 1003 | Matched 1003/1003 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.29417967941677 | 487 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 28/537, present 193/508; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.29417967941677. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25956. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25955

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25953](#phase-25953) · [Earlier phase 22955](../../question_series/browse/probes_sphere.md#phase-22955) (four_fail) · Follow [25957](#phase-25957)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.22511382109704 | 1516 | Clue absent 37/1516, present 390/1563; direction +1. |
| Evaluation rate difference | pass | 0.21943281362202 | 1509 | Clue absent 38/1555, present 368/1509; direction +1. |
| Matched evaluation difference | pass | 0.21914011195531 | 3064 | Matched 3064/3064 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21877012309849 | 1509 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 37/1516, present 390/1563; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21877012309849. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25957. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25956

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25954](#phase-25954) · [Earlier phase 22956](../../question_series/browse/probes_erasure.md#phase-22956) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.010779884991897 | 250 | Ordinary brier. N=1003, baseline 0.1576703377, candidate 0.1468904527. |
| Ordinary midpoint, log loss | pass | 0.028199259269482 | 250 | Ordinary log. N=1003, baseline 0.4819859838, candidate 0.4537867245. |
| Sphere midpoint, Brier loss | pass | 0.01142391408699 | 250 | Sphere brier. N=1003, baseline 0.1573667174, candidate 0.1459428033. |
| Sphere midpoint, log loss | pass | 0.034929367978639 | 250 | Sphere log. N=1003, baseline 0.480023215, candidate 0.445093847. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1003, baseline 0.1576703377, candidate 0.1468904527. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1003, baseline 0.480023215, candidate 0.445093847. Score 0.034929367978639. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25957

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25955](#phase-25955) · [Earlier phase 22957](../../question_series/browse/probes_overlap.md#phase-22957) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0080182884569511 | 757 | Ordinary brier. N=3064, baseline 0.1057942488, candidate 0.0977759603. |
| Ordinary midpoint, log loss | pass | 0.02565732129099 | 757 | Ordinary log. N=3064, baseline 0.350519935, candidate 0.3248626137. |
| Sphere midpoint, Brier loss | pass | 0.0078811552199393 | 757 | Sphere brier. N=3064, baseline 0.1053850647, candidate 0.09750390948. |
| Sphere midpoint, log loss | pass | 0.028919115287124 | 757 | Sphere log. N=3064, baseline 0.3470215443, candidate 0.318102429. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3064, baseline 0.1057942488, candidate 0.0977759603. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3064, baseline 0.3470215443, candidate 0.318102429. Score 0.028919115287124. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25958

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22958](../../question_series/browse/probes_enrichment.md#phase-22958) · [Earlier phase 22958](../../question_series/browse/probes_enrichment.md#phase-22958) (four_pass) · Follow [25959](#phase-25959) / [25960](#phase-25960)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.029833854289925 | 364 | Cross-fitted calibration. N=4124, baseline 0.1892410962, candidate 0.1594072419. |
| Evaluation Brier loss | pass | 0.029805041591956 | 507 | Evaluation. N=4067, baseline 0.1866709427, candidate 0.1568659011. |
| Evaluation squared angular loss | pass | 0.073724965310556 | 507 | Evaluation angular loss. N=4067, baseline 0.4777791195, candidate 0.4040541541. |
| Weakest evaluation block, Brier loss | pass | 0.025966988014231 | 507 | Four block gains 0.03836297, 0.02697502, 0.02596699, 0.02804668. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1892410962, candidate 0.1594072419. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a divisibility-by-three probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03836297, 0.02697502, 0.02596699, 0.02804668. Score 0.025966988014231. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25959 and 25960. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25959

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25958](#phase-25958) · [Earlier phase 22959](../../question_series/browse/probes_compression.md#phase-22959) (four_fail) · Follow [25961](#phase-25961)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.47529017546175 | 507 | Clue absent 121/538, present 355/507; direction +1. |
| Evaluation rate difference | pass | 0.45965963814664 | 486 | Clue absent 131/486, present 377/517; direction +1. |
| Matched evaluation difference | pass | 0.47939203523734 | 1003 | Matched 1003/1003 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.45760202497791 | 486 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 121/538, present 355/507; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.45760202497791. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25961. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25960

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25958](#phase-25958) · [Earlier phase 22960](../../question_series/browse/probes_sphere.md#phase-22960) (four_fail) · Follow [25962](#phase-25962)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.29115984614372 | 1532 | Clue absent 109/1547, present 554/1532; direction +1. |
| Evaluation rate difference | pass | 0.29613286975492 | 1524 | Clue absent 91/1524, present 548/1540; direction +1. |
| Matched evaluation difference | pass | 0.29438506287491 | 3064 | Matched 3064/3064 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.29547670177591 | 1524 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 109/1547, present 554/1532; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.29547670177591. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25962. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25961

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25959](#phase-25959) · [Earlier phase 22961](../../question_series/browse/probes_erasure.md#phase-22961) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.03849658030381 | 250 | Ordinary brier. N=1003, baseline 0.2114607279, candidate 0.1729641476. |
| Ordinary midpoint, log loss | pass | 0.08728066401522 | 250 | Ordinary log. N=1003, baseline 0.6146158048, candidate 0.5273351407. |
| Sphere midpoint, Brier loss | pass | 0.04894749955783 | 250 | Sphere brier. N=1003, baseline 0.2107454913, candidate 0.1617979917. |
| Sphere midpoint, log loss | pass | 0.11892976150378 | 250 | Sphere log. N=1003, baseline 0.6130884538, candidate 0.4941586923. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1003, baseline 0.2114607279, candidate 0.1729641476. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1003, baseline 0.6130884538, candidate 0.4941586923. Score 0.11892976150378. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25962

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25960](#phase-25960) · [Earlier phase 22962](../../question_series/browse/probes_overlap.md#phase-22962) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.01728692728614 | 757 | Ordinary brier. N=3064, baseline 0.1488663435, candidate 0.1315794162. |
| Ordinary midpoint, log loss | pass | 0.045296690644579 | 757 | Ordinary log. N=3064, baseline 0.4624759963, candidate 0.4171793056. |
| Sphere midpoint, Brier loss | pass | 0.018131283687779 | 757 | Sphere brier. N=3064, baseline 0.1484083247, candidate 0.1302770411. |
| Sphere midpoint, log loss | pass | 0.054200690196482 | 757 | Sphere log. N=3064, baseline 0.4602231875, candidate 0.4060224973. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3064, baseline 0.1488663435, candidate 0.1315794162. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3064, baseline 0.4602231875, candidate 0.4060224973. Score 0.054200690196482. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25963

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22963](../../question_series/browse/probes_enrichment.md#phase-22963) · [Earlier phase 22963](../../question_series/browse/probes_enrichment.md#phase-22963) (four_pass) · Follow [25964](#phase-25964) / [25965](#phase-25965)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.016894181306456 | 358 | Cross-fitted calibration. N=4124, baseline 0.1272041754, candidate 0.1103099941. |
| Evaluation Brier loss | pass | 0.015935220479171 | 503 | Evaluation. N=4067, baseline 0.125455123, candidate 0.1095199025. |
| Evaluation squared angular loss | pass | 0.049581328428239 | 503 | Evaluation angular loss. N=4067, baseline 0.3345379482, candidate 0.2849566198. |
| Weakest evaluation block, Brier loss | pass | 0.01368161132143 | 503 | Four block gains 0.01763082, 0.01506112, 0.01368161, 0.01730148. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1272041754, candidate 0.1103099941. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01763082, 0.01506112, 0.01368161, 0.01730148. Score 0.01368161132143. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25964 and 25965. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25964

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25963](#phase-25963) · [Earlier phase 22964](../../question_series/browse/probes_compression.md#phase-22964) (four_fail) · Follow [25966](#phase-25966)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.38938293317021 | 503 | Clue absent 45/503, present 249/520; direction +1. |
| Evaluation rate difference | pass | 0.37260838436462 | 504 | Clue absent 55/521, present 241/504; direction +1. |
| Matched evaluation difference | pass | 0.37244946648324 | 1025 | Matched 1025/1025 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.3706242573805 | 504 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 45/503, present 249/520; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.3706242573805. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25966. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25965

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25963](#phase-25963) · [Earlier phase 22965](../../question_series/browse/probes_sphere.md#phase-22965) (four_fail) · Follow [25967](#phase-25967)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.20244171294274 | 1550 | Clue absent 20/1550, present 334/1551; direction +1. |
| Evaluation rate difference | pass | 0.1965811965812 | 1521 | Clue absent 19/1521, present 318/1521; direction +1. |
| Matched evaluation difference | pass | 0.19708573892575 | 3042 | Matched 3042/3042 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.19592373438527 | 1521 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 20/1550, present 334/1551; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.19592373438527. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25967. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25966

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25964](#phase-25964) · [Earlier phase 22966](../../question_series/browse/probes_erasure.md#phase-22966) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.006251486011678 | 240 | Ordinary brier. N=1025, baseline 0.1786510025, candidate 0.1723995165. |
| Ordinary midpoint, log loss | pass | 0.012657964963962 | 240 | Ordinary log. N=1025, baseline 0.5341233378, candidate 0.5214653729. |
| Sphere midpoint, Brier loss | pass | 0.0062352385093286 | 240 | Sphere brier. N=1025, baseline 0.1780086814, candidate 0.1717734429. |
| Sphere midpoint, log loss | pass | 0.012638323047881 | 240 | Sphere log. N=1025, baseline 0.5317117444, candidate 0.5190734213. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1025, baseline 0.1786510025, candidate 0.1723995165. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1025, baseline 0.5317117444, candidate 0.5190734213. Score 0.012638323047881. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25967

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25965](#phase-25965) · [Earlier phase 22967](../../question_series/browse/probes_overlap.md#phase-22967) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0015891657396146 | 763 | Ordinary brier. N=3042, baseline 0.09113768083, candidate 0.08954851509. |
| Ordinary midpoint, log loss | pass | 0.0054817636349733 | 763 | Ordinary log. N=3042, baseline 0.3093997086, candidate 0.3039179449. |
| Sphere midpoint, Brier loss | pass | 0.0014368060423691 | 763 | Sphere brier. N=3042, baseline 0.09075114479, candidate 0.08931433875. |
| Sphere midpoint, log loss | pass | 0.0050049610945422 | 763 | Sphere log. N=3042, baseline 0.3050485231, candidate 0.300043562. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3042, baseline 0.09113768083, candidate 0.08954851509. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3042, baseline 0.3050485231, candidate 0.300043562. Score 0.0050049610945422. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25968

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22968](../../question_series/browse/probes_enrichment.md#phase-22968) · [Earlier phase 22968](../../question_series/browse/probes_enrichment.md#phase-22968) (four_pass) · Follow [25969](#phase-25969) / [25970](#phase-25970)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.025970836822431 | 358 | Cross-fitted calibration. N=4124, baseline 0.1454207737, candidate 0.1194499369. |
| Evaluation Brier loss | pass | 0.026482048048663 | 503 | Evaluation. N=4067, baseline 0.1446191645, candidate 0.1181371164. |
| Evaluation squared angular loss | pass | 0.078970114405324 | 503 | Evaluation angular loss. N=4067, baseline 0.380090836, candidate 0.3011207216. |
| Weakest evaluation block, Brier loss | pass | 0.021975507049049 | 503 | Four block gains 0.02856626, 0.02197551, 0.02744538, 0.02787872. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1454207737, candidate 0.1194499369. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02856626, 0.02197551, 0.02744538, 0.02787872. Score 0.021975507049049. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25969 and 25970. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25969

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25968](#phase-25968) · [Earlier phase 22969](../../question_series/browse/probes_compression.md#phase-22969) (four_fail) · Follow [25971](#phase-25971)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.42312280165163 | 503 | Clue absent 236/503, present 464/520; direction +1. |
| Evaluation rate difference | pass | 0.42517442037596 | 504 | Clue absent 254/521, present 460/504; direction +1. |
| Matched evaluation difference | pass | 0.42519749624314 | 1025 | Matched 1025/1025 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.42319029339183 | 504 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 236/503, present 464/520; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.42319029339183. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25971. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25970

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25968](#phase-25968) · [Earlier phase 22970](../../question_series/browse/probes_sphere.md#phase-22970) (four_pass) · Follow [25972](#phase-25972)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.28304319793681 | 1550 | Clue absent 0/1550, present 439/1551; direction +1. |
| Evaluation rate difference | pass | 0.28468113083498 | 1521 | Clue absent 0/1521, present 433/1521; direction +1. |
| Matched evaluation difference | pass | 0.28445370796407 | 3042 | Matched 3042/3042 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.28402366863905 | 1521 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/1550, present 439/1551; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.28402366863905. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25972. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25971

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25969](#phase-25969) · [Earlier phase 22971](../../question_series/browse/probes_erasure.md#phase-22971) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.000864311058108 | 240 | Ordinary brier. N=1025, baseline 0.1778803583, candidate 0.1770160473. |
| Ordinary midpoint, log loss | pass | 0.0030512787583306 | 240 | Ordinary log. N=1025, baseline 0.5339065897, candidate 0.530855311. |
| Sphere midpoint, Brier loss | pass | 0.0013436432858511 | 240 | Sphere brier. N=1025, baseline 0.1768608225, candidate 0.1755171792. |
| Sphere midpoint, log loss | pass | 0.0050266011440392 | 240 | Sphere log. N=1025, baseline 0.5306313965, candidate 0.5256047953. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1025, baseline 0.1778803583, candidate 0.1770160473. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1025, baseline 0.5306313965, candidate 0.5256047953. Score 0.0050266011440392. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25972

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25970](#phase-25970) · [Earlier phase 22972](../../question_series/browse/probes_overlap.md#phase-22972) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00037473261657975 | 751 | Ordinary brier. N=3042, baseline 0.1069494797, candidate 0.1065747471. |
| Ordinary midpoint, log loss | pass | 0.0010029128643507 | 751 | Ordinary log. N=3042, baseline 0.3427400449, candidate 0.341737132. |
| Sphere midpoint, Brier loss | pass | 0.00029581345306341 | 751 | Sphere brier. N=3042, baseline 0.1055709645, candidate 0.105275151. |
| Sphere midpoint, log loss | pass | 0.00025419014687894 | 751 | Sphere log. N=3042, baseline 0.3274477567, candidate 0.3271935666. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3042, baseline 0.1069494797, candidate 0.1065747471. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a central-band probe for counts two through five]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3042, baseline 0.3274477567, candidate 0.3271935666. Score 0.00025419014687894. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
