# Fault-tolerant follow-up questions · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25973

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a four-or-more threshold]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22973](../../question_series/browse/probes_enrichment.md#phase-22973) · [Earlier phase 22973](../../question_series/browse/probes_enrichment.md#phase-22973) (four_pass) · Follow [25974](#phase-25974) / [25975](#phase-25975)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.01004811331383 | 351 | Cross-fitted calibration. N=4124, baseline 0.1266055589, candidate 0.1165574456. |
| Evaluation Brier loss | pass | 0.0090706009707996 | 498 | Evaluation. N=4067, baseline 0.1269762093, candidate 0.1179056083. |
| Evaluation squared angular loss | pass | 0.026563261921342 | 498 | Evaluation angular loss. N=4067, baseline 0.3344126041, candidate 0.3078493422. |
| Weakest evaluation block, Brier loss | pass | 0.0061782572518377 | 498 | Four block gains 0.01047162, 0.009020882, 0.006178257, 0.01053834. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a four-or-more threshold]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1266055589, candidate 0.1165574456. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a divisibility-by-three probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01047162, 0.009020882, 0.006178257, 0.01053834. Score 0.0061782572518377. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25974 and 25975. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25974

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25973](#phase-25973) · [Earlier phase 22974](../../question_series/browse/probes_compression.md#phase-22974) (four_fail) · Follow [25976](#phase-25976)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23056548597128 | 1541 | Clue absent 135/1556, present 489/1541; direction +1. |
| Evaluation rate difference | pass | 0.2166647422055 | 1516 | Clue absent 130/1516, present 463/1531; direction +1. |
| Matched evaluation difference | pass | 0.21595677086472 | 3047 | Matched 3047/3047 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21600511159864 | 1516 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 135/1556, present 489/1541; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21600511159864. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25976. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25975

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25973](#phase-25973) · [Earlier phase 22975](../../question_series/browse/probes_sphere.md#phase-22975) (four_pass) · Follow [25977](#phase-25977)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.048192771084337 | 498 | Clue absent 0/529, present 24/498; direction +1. |
| Evaluation rate difference | fail | 0.076045627376426 | 494 | Clue absent 0/494, present 40/526; direction +1. |
| Matched evaluation difference | fail | 0.074532596145306 | 1020 | Matched 1020/1020 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.07402133587845 | 494 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/529, present 24/498; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.07402133587845. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25977. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25976

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25974](#phase-25974) · [Earlier phase 22976](../../question_series/browse/probes_erasure.md#phase-22976) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0014771177900157 | 738 | Ordinary brier. N=3047, baseline 0.1476366209, candidate 0.1461595031. |
| Ordinary midpoint, log loss | pass | 0.0052045728696067 | 738 | Ordinary log. N=3047, baseline 0.463765459, candidate 0.4585608861. |
| Sphere midpoint, Brier loss | pass | 0.0016483686088618 | 738 | Sphere brier. N=3047, baseline 0.1474540142, candidate 0.1458056455. |
| Sphere midpoint, log loss | pass | 0.0063369506039825 | 738 | Sphere log. N=3047, baseline 0.4628736689, candidate 0.4565367183. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3047, baseline 0.1476366209, candidate 0.1461595031. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an endpoint probe for zero or seven]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3047, baseline 0.4628736689, candidate 0.4565367183. Score 0.0063369506039825. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25977

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25975](#phase-25975) · [Earlier phase 22977](../../question_series/browse/probes_overlap.md#phase-22977) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00064531628353455 | 498 | Ordinary brier. N=1020, baseline 0.03711569888, candidate 0.03776101517. |
| Ordinary midpoint, log loss | fail | -0.013219465707758 | 498 | Ordinary log. N=1020, baseline 0.1535950296, candidate 0.1668144953. |
| Sphere midpoint, Brier loss | fail | -0.00064807135716669 | 498 | Sphere brier. N=1020, baseline 0.03712218752, candidate 0.03777025888. |
| Sphere midpoint, log loss | fail | -0.0146085898854 | 498 | Sphere log. N=1020, baseline 0.1523899392, candidate 0.1669985291. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1020, baseline 0.03711569888, candidate 0.03776101517. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a central-band probe for counts two through five]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1020, baseline 0.1523899392, candidate 0.1669985291. Score -0.0146085898854. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25978

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a four-or-more threshold]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22978](../../question_series/browse/probes_enrichment.md#phase-22978) · [Earlier phase 22978](../../question_series/browse/probes_enrichment.md#phase-22978) (four_pass) · Follow [25979](#phase-25979) / [25980](#phase-25980)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.028794102704573 | 365 | Cross-fitted calibration. N=4124, baseline 0.1905190137, candidate 0.161724911. |
| Evaluation Brier loss | pass | 0.0353662434545 | 504 | Evaluation. N=4067, baseline 0.1950570792, candidate 0.1596908358. |
| Evaluation squared angular loss | pass | 0.085022222411045 | 504 | Evaluation angular loss. N=4067, baseline 0.4912194029, candidate 0.4061971805. |
| Weakest evaluation block, Brier loss | pass | 0.03171736899448 | 504 | Four block gains 0.03884229, 0.03892431, 0.03218756, 0.03171737. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a four-or-more threshold]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1905190137, candidate 0.161724911. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an endpoint probe for zero or seven]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03884229, 0.03892431, 0.03218756, 0.03171737. Score 0.03171736899448. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25979 and 25980. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25979

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25978](#phase-25978) · [Earlier phase 22979](../../question_series/browse/probes_compression.md#phase-22979) (four_fail) · Follow [25981](#phase-25981)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.3737232244553 | 1496 | Clue absent 209/1496, present 822/1601; direction +1. |
| Evaluation rate difference | pass | 0.41132409321329 | 1471 | Clue absent 211/1576, present 802/1471; direction +1. |
| Matched evaluation difference | pass | 0.40628384559857 | 3047 | Matched 3047/3047 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.41064428355999 | 1471 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 209/1496, present 822/1601; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.41064428355999. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25981. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25980

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25978](#phase-25978) · [Earlier phase 22980](../../question_series/browse/probes_sphere.md#phase-22980) (four_pass) · Follow [25982](#phase-25982)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.21428571428571 | 504 | Clue absent 0/523, present 108/504; direction +1. |
| Evaluation rate difference | pass | 0.25769230769231 | 500 | Clue absent 0/500, present 134/520; direction +1. |
| Matched evaluation difference | pass | 0.25788369304556 | 1020 | Matched 1020/1020 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.25569230769231 | 500 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/523, present 108/504; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.25569230769231. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25982. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25981

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25979](#phase-25979) · [Earlier phase 22981](../../question_series/browse/probes_erasure.md#phase-22981) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.027597166343992 | 738 | Ordinary brier. N=3047, baseline 0.192312224, candidate 0.1647150577. |
| Ordinary midpoint, log loss | pass | 0.064028512294733 | 738 | Ordinary log. N=3047, baseline 0.5678676387, candidate 0.5038391264. |
| Sphere midpoint, Brier loss | pass | 0.032238019106819 | 738 | Sphere brier. N=3047, baseline 0.1917275605, candidate 0.1594895414. |
| Sphere midpoint, log loss | pass | 0.08373682672039 | 738 | Sphere log. N=3047, baseline 0.5661143659, candidate 0.4823775392. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3047, baseline 0.192312224, candidate 0.1647150577. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3047, baseline 0.5661143659, candidate 0.4823775392. Score 0.08373682672039. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25982

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25980](#phase-25980) · [Earlier phase 22982](../../question_series/browse/probes_overlap.md#phase-22982) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.022685447312413 | 240 | Ordinary brier. N=1020, baseline 0.1037545539, candidate 0.0810691066. |
| Ordinary midpoint, log loss | pass | 0.080708672732351 | 240 | Ordinary log. N=1020, baseline 0.3334817465, candidate 0.2527730738. |
| Sphere midpoint, Brier loss | pass | 0.021105236860536 | 240 | Sphere brier. N=1020, baseline 0.1032751134, candidate 0.08216987654. |
| Sphere midpoint, log loss | pass | 0.080178539619994 | 240 | Sphere log. N=1020, baseline 0.3242766021, candidate 0.2440980625. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1020, baseline 0.1037545539, candidate 0.0810691066. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1020, baseline 0.3242766021, candidate 0.2440980625. Score 0.080178539619994. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25983

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22983](../../question_series/browse/probes_enrichment.md#phase-22983) · [Earlier phase 22983](../../question_series/browse/probes_enrichment.md#phase-22983) (four_pass) · Follow [25984](#phase-25984) / [25985](#phase-25985)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.010135665310207 | 366 | Cross-fitted calibration. N=4124, baseline 0.1267564271, candidate 0.1166207617. |
| Evaluation Brier loss | pass | 0.0097235380656595 | 497 | Evaluation. N=4067, baseline 0.1253332473, candidate 0.1156097092. |
| Evaluation squared angular loss | pass | 0.02702567574563 | 497 | Evaluation angular loss. N=4067, baseline 0.3293641618, candidate 0.302338486. |
| Weakest evaluation block, Brier loss | pass | 0.0068676649082279 | 497 | Four block gains 0.01124325, 0.009878072, 0.006867665, 0.01085046. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1267564271, candidate 0.1166207617. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a divisibility-by-three probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01124325, 0.009878072, 0.006867665, 0.01085046. Score 0.0068676649082279. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25984 and 25985. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25984

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25983](#phase-25983) · [Earlier phase 22984](../../question_series/browse/probes_compression.md#phase-22984) (four_fail) · Follow [25986](#phase-25986)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23118809551526 | 1542 | Clue absent 135/1571, present 489/1542; direction +1. |
| Evaluation rate difference | pass | 0.22711656281433 | 1501 | Clue absent 130/1501, present 480/1530; direction +1. |
| Matched evaluation difference | pass | 0.22617593028681 | 3031 | Matched 3031/3031 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.22645034029601 | 1501 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 135/1571, present 489/1542; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.22645034029601. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25986. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25985

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25983](#phase-25983) · [Earlier phase 22985](../../question_series/browse/probes_sphere.md#phase-22985) (four_pass) · Follow [25987](#phase-25987)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.048289738430583 | 497 | Clue absent 0/514, present 24/497; direction +1. |
| Evaluation rate difference | fail | 0.043643263757116 | 509 | Clue absent 0/509, present 23/527; direction +1. |
| Matched evaluation difference | fail | 0.04456856743139 | 1036 | Matched 1036/1036 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.041678627214876 | 509 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/514, present 24/497; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.041678627214876. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25987. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25986

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25984](#phase-25984) · [Earlier phase 22986](../../question_series/browse/probes_erasure.md#phase-22986) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0025762689453389 | 757 | Ordinary brier. N=3031, baseline 0.1509696114, candidate 0.1483933424. |
| Ordinary midpoint, log loss | pass | 0.0070139043299038 | 757 | Ordinary log. N=3031, baseline 0.4710981946, candidate 0.4640842903. |
| Sphere midpoint, Brier loss | pass | 0.0025685912894425 | 757 | Sphere brier. N=3031, baseline 0.1508243995, candidate 0.1482558082. |
| Sphere midpoint, log loss | pass | 0.0072947063870811 | 757 | Sphere log. N=3031, baseline 0.4703116006, candidate 0.4630168942. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3031, baseline 0.1509696114, candidate 0.1483933424. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3031, baseline 0.4703116006, candidate 0.4630168942. Score 0.0072947063870811. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25987

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25985](#phase-25985) · [Earlier phase 22987](../../question_series/browse/probes_overlap.md#phase-22987) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00042501560271928 | 497 | Ordinary brier. N=1036, baseline 0.02133423843, candidate 0.02175925403. |
| Ordinary midpoint, log loss | fail | -0.0097365071386526 | 497 | Ordinary log. N=1036, baseline 0.09778766656, candidate 0.1075241737. |
| Sphere midpoint, Brier loss | fail | -0.00045663479070502 | 497 | Sphere brier. N=1036, baseline 0.02130202258, candidate 0.02175865737. |
| Sphere midpoint, log loss | fail | -0.011539594119772 | 497 | Sphere log. N=1036, baseline 0.0959972756, candidate 0.1075368697. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1036, baseline 0.02133423843, candidate 0.02175925403. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a four-or-more threshold]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1036, baseline 0.0959972756, candidate 0.1075368697. Score -0.011539594119772. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25988

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22988](../../question_series/browse/probes_enrichment.md#phase-22988) · [Earlier phase 22988](../../question_series/browse/probes_enrichment.md#phase-22988) (four_pass) · Follow [25989](#phase-25989) / [25990](#phase-25990)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.028875306514153 | 367 | Cross-fitted calibration. N=4124, baseline 0.1922348002, candidate 0.1633594937. |
| Evaluation Brier loss | pass | 0.035316058796541 | 503 | Evaluation. N=4067, baseline 0.192848671, candidate 0.1575326122. |
| Evaluation squared angular loss | pass | 0.084858465622968 | 503 | Evaluation angular loss. N=4067, baseline 0.4876295085, candidate 0.4027710429. |
| Weakest evaluation block, Brier loss | pass | 0.03164048664529 | 503 | Four block gains 0.0387953, 0.03815913, 0.03287804, 0.03164049. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1922348002, candidate 0.1633594937. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an endpoint probe for zero or seven]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0387953, 0.03815913, 0.03287804, 0.03164049. Score 0.03164048664529. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25989 and 25990. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25989

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25988](#phase-25988) · [Earlier phase 22989](../../question_series/browse/probes_compression.md#phase-22989) (four_fail) · Follow [25991](#phase-25991)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.36871203096836 | 1516 | Clue absent 209/1516, present 809/1597; direction +1. |
| Evaluation rate difference | pass | 0.4196501241776 | 1475 | Clue absent 211/1556, present 819/1475; direction +1. |
| Matched evaluation difference | pass | 0.4115245106456 | 3031 | Matched 3031/3031 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.4189721580759 | 1475 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 209/1516, present 809/1597; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.4189721580759. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25991. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25990

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25988](#phase-25988) · [Earlier phase 22990](../../question_series/browse/probes_sphere.md#phase-22990) (four_pass) · Follow [25992](#phase-25992)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23818897637795 | 503 | Clue absent 0/503, present 121/508; direction +1. |
| Evaluation rate difference | pass | 0.22674418604651 | 516 | Clue absent 0/520, present 117/516; direction +1. |
| Matched evaluation difference | pass | 0.23588709677419 | 1036 | Matched 1036/1036 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.22480620155039 | 516 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/503, present 121/508; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.22480620155039. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25992. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25991

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25989](#phase-25989) · [Earlier phase 22991](../../question_series/browse/probes_erasure.md#phase-22991) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.02861481941888 | 744 | Ordinary brier. N=3031, baseline 0.1945021172, candidate 0.1658872978. |
| Ordinary midpoint, log loss | pass | 0.066270161315083 | 744 | Ordinary log. N=3031, baseline 0.5721755287, candidate 0.5059053674. |
| Sphere midpoint, Brier loss | pass | 0.033165057008044 | 744 | Sphere brier. N=3031, baseline 0.1940118055, candidate 0.1608467485. |
| Sphere midpoint, log loss | pass | 0.085738377473206 | 744 | Sphere log. N=3031, baseline 0.5706390504, candidate 0.4849006729. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3031, baseline 0.1945021172, candidate 0.1658872978. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3031, baseline 0.5706390504, candidate 0.4849006729. Score 0.085738377473206. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25992

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25990](#phase-25990) · [Earlier phase 22992](../../question_series/browse/probes_overlap.md#phase-22992) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.019756556237758 | 244 | Ordinary brier. N=1036, baseline 0.09028319381, candidate 0.07052663758. |
| Ordinary midpoint, log loss | pass | 0.069306133773903 | 244 | Ordinary log. N=1036, baseline 0.3015263899, candidate 0.2322202561. |
| Sphere midpoint, Brier loss | pass | 0.018966029832266 | 244 | Sphere brier. N=1036, baseline 0.08931445944, candidate 0.07034842961. |
| Sphere midpoint, log loss | pass | 0.071104438908707 | 244 | Sphere log. N=1036, baseline 0.2896062436, candidate 0.2185018047. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1036, baseline 0.09028319381, candidate 0.07052663758. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1036, baseline 0.2896062436, candidate 0.2185018047. Score 0.071104438908707. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25993

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22993](../../question_series/browse/probes_enrichment.md#phase-22993) · [Earlier phase 22993](../../question_series/browse/probes_enrichment.md#phase-22993) (four_pass) · Follow [25994](#phase-25994) / [25995](#phase-25995)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0025877176353018 | 373 | Cross-fitted calibration. N=4124, baseline 0.1242438678, candidate 0.1216561502. |
| Evaluation Brier loss | pass | 0.0022826121623129 | 515 | Evaluation. N=4067, baseline 0.1234997403, candidate 0.1212171282. |
| Evaluation squared angular loss | pass | 0.0067914111123165 | 515 | Evaluation angular loss. N=4067, baseline 0.3222449489, candidate 0.3154535378. |
| Weakest evaluation block, Brier loss | pass | 0.0019676121878283 | 515 | Four block gains 0.002122802, 0.002424996, 0.002631202, 0.001967612. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1242438678, candidate 0.1216561502. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a four-or-more threshold]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.002122802, 0.002424996, 0.002631202, 0.001967612. Score 0.0019676121878283. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25994 and 25995. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25994

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25993](#phase-25993) · [Earlier phase 22994](../../question_series/browse/probes_compression.md#phase-22994) (four_fail) · Follow [25996](#phase-25996)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11944543792049 | 1516 | Clue absent 227/1516, present 421/1564; direction +1. |
| Evaluation rate difference | pass | 0.11028584481736 | 1508 | Clue absent 237/1556, present 396/1508; direction +1. |
| Matched evaluation difference | pass | 0.11101719248563 | 3064 | Matched 3064/3064 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.10962271484388 | 1508 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 227/1516, present 421/1564; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a four-or-more threshold], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.10962271484388. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25996. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25995

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25993](#phase-25993) · [Earlier phase 22995](../../question_series/browse/probes_sphere.md#phase-22995) (four_pass) · Follow [25997](#phase-25997)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 515 | Clue absent 0/529, present 0/515; direction +1. |
| Evaluation rate difference | fail | 0 | 494 | Clue absent 0/494, present 0/509; direction +1. |
| Matched evaluation difference | fail | 0 | 1003 | Matched 1003/1003 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0020242914979757 | 494 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/529, present 0/515; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a four-or-more threshold], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0020242914979757. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25997. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25996

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25994](#phase-25994) · [Earlier phase 22996](../../question_series/browse/probes_erasure.md#phase-22996) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0018501416809585 | 753 | Ordinary brier. N=3064, baseline 0.1615212435, candidate 0.1596711018. |
| Ordinary midpoint, log loss | pass | 0.0053309001059836 | 753 | Ordinary log. N=3064, baseline 0.5021407976, candidate 0.4968098975. |
| Sphere midpoint, Brier loss | pass | 0.0018376975754128 | 753 | Sphere brier. N=3064, baseline 0.1615074624, candidate 0.1596697648. |
| Sphere midpoint, log loss | pass | 0.0053453713161682 | 753 | Sphere log. N=3064, baseline 0.5020849634, candidate 0.4967395921. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3064, baseline 0.1615212435, candidate 0.1596711018. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an endpoint probe for zero or seven]. Third clue [a four-or-more threshold]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3064, baseline 0.5020849634, candidate 0.4967395921. Score 0.0053453713161682. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25997

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25995](#phase-25995) · [Earlier phase 22997](../../question_series/browse/probes_overlap.md#phase-22997) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -2.0608109938778e-09 | 502 | Ordinary brier. N=1003, baseline 5.147428206e-07, candidate 5.168036316e-07. |
| Ordinary midpoint, log loss | fail | -1.2315521513481e-06 | 502 | Ordinary log. N=1003, baseline 0.000717684761, candidate 0.0007189163131. |
| Sphere midpoint, Brier loss | fail | -1.6035995126973e-09 | 502 | Sphere brier. N=1003, baseline 4.857710105e-07, candidate 4.873746101e-07. |
| Sphere midpoint, log loss | fail | -9.9700617957961e-07 | 502 | Sphere log. N=1003, baseline 0.0006971943356, candidate 0.0006981913418. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1003, baseline 5.147428206e-07, candidate 5.168036316e-07. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an endpoint probe for zero or seven]. Third clue [a four-or-more threshold]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1003, baseline 0.0006971943356, candidate 0.0006981913418. Score -9.9700617957961e-07. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25998

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22998](../../question_series/browse/probes_enrichment.md#phase-22998) · [Earlier phase 22998](../../question_series/browse/probes_enrichment.md#phase-22998) (four_pass) · Follow [25999](#phase-25999) / [26000](#phase-26000)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.038807512878561 | 352 | Cross-fitted calibration. N=4124, baseline 0.1741616741, candidate 0.1353541612. |
| Evaluation Brier loss | pass | 0.043993094223684 | 502 | Evaluation. N=4067, baseline 0.1764656909, candidate 0.1324725967. |
| Evaluation squared angular loss | pass | 0.098276427303943 | 502 | Evaluation angular loss. N=4067, baseline 0.4387444124, candidate 0.3404679851. |
| Weakest evaluation block, Brier loss | pass | 0.036990866470138 | 502 | Four block gains 0.04614873, 0.05204029, 0.04116967, 0.03699087. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1741616741, candidate 0.1353541612. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an endpoint probe for zero or seven]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.04614873, 0.05204029, 0.04116967, 0.03699087. Score 0.036990866470138. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25999 and 26000. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25999

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25998](#phase-25998) · [Earlier phase 22999](../../question_series/browse/probes_compression.md#phase-22999) (four_fail) · Follow [26001](#phase-26001)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.45723767866926 | 1517 | Clue absent 209/1517, present 930/1563; direction +1. |
| Evaluation rate difference | pass | 0.48458701169191 | 1509 | Clue absent 211/1555, present 936/1509; direction +1. |
| Matched evaluation difference | pass | 0.4843149462552 | 3064 | Matched 3064/3064 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.48392432116838 | 1509 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 209/1517, present 930/1563; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.48392432116838. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26001. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26000

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25998](#phase-25998) · [Earlier phase 23000](../../question_series/browse/probes_sphere.md#phase-23000) (four_pass) · Follow [26002](#phase-26002)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 502 | Clue absent 0/502, present 0/542; direction +1. |
| Evaluation rate difference | fail | 0 | 482 | Clue absent 0/521, present 0/482; direction +1. |
| Matched evaluation difference | fail | 0 | 1003 | Matched 1003/1003 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0019193857965451 | 482 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/502, present 0/542; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0019193857965451. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 26002. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 26001

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25999](#phase-25999) · [Earlier phase 23001](../../question_series/browse/probes_erasure.md#phase-23001) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00019600583555521 | 753 | Ordinary brier. N=3064, baseline 0.1919762598, candidate 0.191780254. |
| Ordinary midpoint, log loss | pass | 0.00046909988551047 | 753 | Ordinary log. N=3064, baseline 0.5687339268, candidate 0.5682648269. |
| Sphere midpoint, Brier loss | pass | 0.0002464430731875 | 753 | Sphere brier. N=3064, baseline 0.1909482954, candidate 0.1907018524. |
| Sphere midpoint, log loss | pass | 0.0006121898595729 | 753 | Sphere log. N=3064, baseline 0.5659447032, candidate 0.5653325133. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3064, baseline 0.1919762598, candidate 0.191780254. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3064, baseline 0.5659447032, candidate 0.5653325133. Score 0.0006121898595729. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26002

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26000](#phase-26000) · [Earlier phase 23002](../../question_series/browse/probes_overlap.md#phase-23002) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 2.0608109938778e-09 | 502 | Ordinary brier. N=1003, baseline 5.168036316e-07, candidate 5.147428206e-07. |
| Ordinary midpoint, log loss | pass | 1.2315521513481e-06 | 502 | Ordinary log. N=1003, baseline 0.0007189163131, candidate 0.000717684761. |
| Sphere midpoint, Brier loss | pass | 1.6035995126973e-09 | 502 | Sphere brier. N=1003, baseline 4.873746101e-07, candidate 4.857710105e-07. |
| Sphere midpoint, log loss | pass | 9.9700617957961e-07 | 502 | Sphere log. N=1003, baseline 0.0006981913418, candidate 0.0006971943356. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1003, baseline 5.168036316e-07, candidate 5.147428206e-07. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a four-or-more threshold]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1003, baseline 0.0006981913418, candidate 0.0006971943356. Score 9.9700617957961e-07. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26003

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23003](../../question_series/browse/probes_enrichment.md#phase-23003) · [Earlier phase 23003](../../question_series/browse/probes_enrichment.md#phase-23003) (four_pass) · Follow [26004](#phase-26004) / [26005](#phase-26005)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.010513638269162 | 352 | Cross-fitted calibration. N=4124, baseline 0.1264693233, candidate 0.115955685. |
| Evaluation Brier loss | pass | 0.0096692295386551 | 502 | Evaluation. N=4067, baseline 0.1249465089, candidate 0.1152772794. |
| Evaluation squared angular loss | pass | 0.026735296418025 | 502 | Evaluation angular loss. N=4067, baseline 0.3277522002, candidate 0.3010169037. |
| Weakest evaluation block, Brier loss | pass | 0.0060967110801009 | 502 | Four block gains 0.01048089, 0.01186555, 0.006096711, 0.01020594. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1264693233, candidate 0.115955685. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a divisibility-by-three probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01048089, 0.01186555, 0.006096711, 0.01020594. Score 0.0060967110801009. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26004 and 26005. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26004

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26003](#phase-26003) · [Earlier phase 23004](../../question_series/browse/probes_compression.md#phase-23004) (four_fail) · Follow [26006](#phase-26006)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23631053854576 | 1533 | Clue absent 135/1583, present 493/1533; direction +1. |
| Evaluation rate difference | pass | 0.22718301113079 | 1489 | Clue absent 130/1489, present 484/1539; direction +1. |
| Matched evaluation difference | pass | 0.22860749287947 | 3028 | Matched 3028/3028 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.22651141945853 | 1489 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 135/1583, present 493/1533; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.22651141945853. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26006. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26005

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26003](#phase-26003) · [Earlier phase 23005](../../question_series/browse/probes_sphere.md#phase-23005) (four_pass) · Follow [26007](#phase-26007)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.039525691699605 | 502 | Clue absent 0/502, present 20/506; direction +1. |
| Evaluation rate difference | fail | 0.036679536679537 | 518 | Clue absent 0/521, present 19/518; direction +1. |
| Matched evaluation difference | fail | 0.037557637959244 | 1039 | Matched 1039/1039 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.034749034749035 | 518 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/502, present 20/506; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.034749034749035. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 26007. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 26006

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26004](#phase-26004) · [Earlier phase 23006](../../question_series/browse/probes_erasure.md#phase-23006) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00268691795104 | 743 | Ordinary brier. N=3028, baseline 0.1517328673, candidate 0.1490459494. |
| Ordinary midpoint, log loss | pass | 0.00726660973438 | 743 | Ordinary log. N=3028, baseline 0.4728829022, candidate 0.4656162924. |
| Sphere midpoint, Brier loss | pass | 0.0026767408474238 | 743 | Sphere brier. N=3028, baseline 0.1515855452, candidate 0.1489088044. |
| Sphere midpoint, log loss | pass | 0.0075443125616639 | 743 | Sphere log. N=3028, baseline 0.4720843886, candidate 0.4645400761. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3028, baseline 0.1517328673, candidate 0.1490459494. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3028, baseline 0.4720843886, candidate 0.4645400761. Score 0.0075443125616639. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26007

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26005](#phase-26005) · [Earlier phase 23007](../../question_series/browse/probes_overlap.md#phase-23007) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0002663688450049 | 485 | Ordinary brier. N=1039, baseline 0.01769280994, candidate 0.01795917879. |
| Ordinary midpoint, log loss | fail | -0.007379650077155 | 485 | Ordinary log. N=1039, baseline 0.08408273261, candidate 0.09146238269. |
| Sphere midpoint, Brier loss | fail | -0.00028865809168674 | 485 | Sphere brier. N=1039, baseline 0.01767039229, candidate 0.01795905038. |
| Sphere midpoint, log loss | fail | -0.0088279533881109 | 485 | Sphere log. N=1039, baseline 0.08263138365, candidate 0.09145933704. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1039, baseline 0.01769280994, candidate 0.01795917879. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a four-or-more threshold]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1039, baseline 0.08263138365, candidate 0.09145933704. Score -0.0088279533881109. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 26008

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23008](../../question_series/browse/probes_enrichment.md#phase-23008) · [Earlier phase 23008](../../question_series/browse/probes_enrichment.md#phase-23008) (four_pass) · Follow [26009](#phase-26009) / [26010](#phase-26010)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.037671585967955 | 352 | Cross-fitted calibration. N=4124, baseline 0.175425706, candidate 0.1377541201. |
| Evaluation Brier loss | pass | 0.038108351515415 | 502 | Evaluation. N=4067, baseline 0.1753254092, candidate 0.1372170577. |
| Evaluation squared angular loss | pass | 0.08519056177369 | 502 | Evaluation angular loss. N=4067, baseline 0.4345974622, candidate 0.3494069004. |
| Weakest evaluation block, Brier loss | pass | 0.03372503327619 | 502 | Four block gains 0.04499027, 0.04004891, 0.03372503, 0.03391996. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.175425706, candidate 0.1377541201. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a divisibility-by-three probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.04499027, 0.04004891, 0.03372503, 0.03391996. Score 0.03372503327619. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26009 and 26010. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26009

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26008](#phase-26008) · [Earlier phase 23009](../../question_series/browse/probes_compression.md#phase-23009) (four_fail) · Follow [26011](#phase-26011)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.44766124416346 | 1533 | Clue absent 230/1583, present 909/1533; direction +1. |
| Evaluation rate difference | pass | 0.45194628488491 | 1489 | Clue absent 222/1489, present 925/1539; direction +1. |
| Matched evaluation difference | pass | 0.45280665026129 | 3028 | Matched 3028/3028 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.45127469321265 | 1489 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 230/1583, present 909/1533; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.45127469321265. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26011. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26010

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26008](#phase-26008) · [Earlier phase 23010](../../question_series/browse/probes_sphere.md#phase-23010) (four_pass) · Follow [26012](#phase-26012)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 502 | Clue absent 0/502, present 0/506; direction +1. |
| Evaluation rate difference | fail | 0 | 518 | Clue absent 0/521, present 0/518; direction +1. |
| Matched evaluation difference | fail | 0 | 1039 | Matched 1039/1039 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0019193857965451 | 518 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/502, present 0/506; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0019193857965451. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 26012. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 26011

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26009](#phase-26009) · [Earlier phase 23011](../../question_series/browse/probes_erasure.md#phase-23011) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00034811677862423 | 743 | Ordinary brier. N=3028, baseline 0.197373374, candidate 0.1970252572. |
| Ordinary midpoint, log loss | pass | 0.00071876861058773 | 743 | Ordinary log. N=3028, baseline 0.5805115674, candidate 0.5797927988. |
| Sphere midpoint, Brier loss | pass | 0.00037926539071156 | 743 | Sphere brier. N=3028, baseline 0.1966016804, candidate 0.196222415. |
| Sphere midpoint, log loss | pass | 0.00079290123108078 | 743 | Sphere log. N=3028, baseline 0.5784159853, candidate 0.577623084. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3028, baseline 0.197373374, candidate 0.1970252572. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3028, baseline 0.5784159853, candidate 0.577623084. Score 0.00079290123108078. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26012

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26010](#phase-26010) · [Earlier phase 23012](../../question_series/browse/probes_overlap.md#phase-23012) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -2.4082762719513e-09 | 485 | Ordinary brier. N=1039, baseline 5.518047103e-07, candidate 5.542129866e-07. |
| Ordinary midpoint, log loss | fail | -1.3896629313502e-06 | 485 | Ordinary log. N=1039, baseline 0.0007431090393, candidate 0.0007444987023. |
| Sphere midpoint, Brier loss | fail | -1.8740009418407e-09 | 485 | Sphere brier. N=1039, baseline 5.207990578e-07, candidate 5.226730587e-07. |
| Sphere midpoint, log loss | fail | -1.1249877519863e-06 | 485 | Sphere log. N=1039, baseline 0.0007219226725, candidate 0.0007230476602. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1039, baseline 5.518047103e-07, candidate 5.542129866e-07. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a four-or-more threshold]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1039, baseline 0.0007219226725, candidate 0.0007230476602. Score -1.1249877519863e-06. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 26013

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23013](../../question_series/browse/probes_enrichment.md#phase-23013) · [Earlier phase 23013](../../question_series/browse/probes_enrichment.md#phase-23013) (four_pass) · Follow [26014](#phase-26014) / [26015](#phase-26015)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.01639007532401 | 356 | Cross-fitted calibration. N=4124, baseline 0.131272223, candidate 0.1148821477. |
| Evaluation Brier loss | pass | 0.015151605452427 | 505 | Evaluation. N=4067, baseline 0.1299429596, candidate 0.1147913541. |
| Evaluation squared angular loss | pass | 0.047659852208551 | 505 | Evaluation angular loss. N=4067, baseline 0.346492722, candidate 0.2988328698. |
| Weakest evaluation block, Brier loss | pass | 0.012880477344 | 505 | Four block gains 0.01699209, 0.01548117, 0.01288048, 0.01525417. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.131272223, candidate 0.1148821477. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01699209, 0.01548117, 0.01288048, 0.01525417. Score 0.012880477344. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26014 and 26015. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26014

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26013](#phase-26013) · [Earlier phase 23014](../../question_series/browse/probes_compression.md#phase-23014) (four_fail) · Follow [26016](#phase-26016)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.2800975816432 | 1543 | Clue absent 59/1548, present 491/1543; direction +1. |
| Evaluation rate difference | pass | 0.2739022811815 | 1524 | Clue absent 62/1524, present 481/1529; direction +1. |
| Matched evaluation difference | pass | 0.27555813305662 | 3053 | Matched 3053/3053 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.27324611320249 | 1524 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 59/1548, present 491/1543; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.27324611320249. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26016. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26015

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26013](#phase-26013) · [Earlier phase 23015](../../question_series/browse/probes_sphere.md#phase-23015) (four_pass) · Follow [26017](#phase-26017)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16236123612361 | 505 | Clue absent 6/505, present 92/528; direction +1. |
| Evaluation rate difference | pass | 0.13409204135011 | 496 | Clue absent 12/518, present 78/496; direction +1. |
| Matched evaluation difference | pass | 0.13786258560057 | 1014 | Matched 1014/1014 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13207591231785 | 496 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 6/505, present 92/528; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13207591231785. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26017. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26016

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26014](#phase-26014) · [Earlier phase 23016](../../question_series/browse/probes_erasure.md#phase-23016) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.011526314224978 | 765 | Ordinary brier. N=3053, baseline 0.1319542982, candidate 0.120427984. |
| Ordinary midpoint, log loss | pass | 0.031704383140539 | 765 | Ordinary log. N=3053, baseline 0.4174879179, candidate 0.3857835348. |
| Sphere midpoint, Brier loss | pass | 0.011672180583327 | 765 | Sphere brier. N=3053, baseline 0.1314839653, candidate 0.1198117847. |
| Sphere midpoint, log loss | pass | 0.037072051666042 | 765 | Sphere log. N=3053, baseline 0.4142948643, candidate 0.3772228127. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3053, baseline 0.1319542982, candidate 0.120427984. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3053, baseline 0.4142948643, candidate 0.3772228127. Score 0.037072051666042. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26017

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26015](#phase-26015) · [Earlier phase 23017](../../question_series/browse/probes_overlap.md#phase-23017) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0024448167817618 | 244 | Ordinary brier. N=1014, baseline 0.077114874, candidate 0.07467005721. |
| Ordinary midpoint, log loss | pass | 0.010665419529394 | 244 | Ordinary log. N=1014, baseline 0.2760749848, candidate 0.2654095652. |
| Sphere midpoint, Brier loss | pass | 0.002403802814644 | 244 | Sphere brier. N=1014, baseline 0.0769286196, candidate 0.07452481678. |
| Sphere midpoint, log loss | pass | 0.0122394861069 | 244 | Sphere log. N=1014, baseline 0.2737340915, candidate 0.2614946054. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1014, baseline 0.077114874, candidate 0.07467005721. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1014, baseline 0.2737340915, candidate 0.2614946054. Score 0.0122394861069. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26018

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23018](../../question_series/browse/probes_enrichment.md#phase-23018) · [Earlier phase 23018](../../question_series/browse/probes_enrichment.md#phase-23018) (four_pass) · Follow [26019](#phase-26019) / [26020](#phase-26020)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.028446292054705 | 370 | Cross-fitted calibration. N=4124, baseline 0.1996646788, candidate 0.1712183868. |
| Evaluation Brier loss | pass | 0.033715888949431 | 510 | Evaluation. N=4067, baseline 0.2021377936, candidate 0.1684219047. |
| Evaluation squared angular loss | pass | 0.081475909431826 | 510 | Evaluation angular loss. N=4067, baseline 0.5107985028, candidate 0.4293225934. |
| Weakest evaluation block, Brier loss | pass | 0.028700488996288 | 510 | Four block gains 0.03752612, 0.0373436, 0.03157467, 0.02870049. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1996646788, candidate 0.1712183868. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an endpoint probe for zero or seven]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03752612, 0.0373436, 0.03157467, 0.02870049. Score 0.028700488996288. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26019 and 26020. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26019

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26018](#phase-26018) · [Earlier phase 23019](../../question_series/browse/probes_compression.md#phase-23019) (mixed) · Follow [26021](#phase-26021)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.34366577609773 | 1509 | Clue absent 172/1509, present 724/1582; direction +1. |
| Evaluation rate difference | pass | 0.38372687183054 | 1490 | Clue absent 166/1563, present 730/1490; direction +1. |
| Matched evaluation difference | pass | 0.38045130258695 | 3053 | Matched 3053/3053 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.38305573089095 | 1490 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 172/1509, present 724/1582; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.38305573089095. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26021. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26020

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26018](#phase-26018) · [Earlier phase 23020](../../question_series/browse/probes_sphere.md#phase-23020) (four_pass) · Follow [26022](#phase-26022)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.32133243354703 | 510 | Clue absent 37/510, present 206/523; direction +1. |
| Evaluation rate difference | pass | 0.32345834646496 | 501 | Clue absent 45/513, present 206/501; direction +1. |
| Matched evaluation difference | pass | 0.33619264327926 | 1014 | Matched 1014/1014 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.32146233848093 | 501 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 37/510, present 206/523; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.32146233848093. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26022. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26021

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26019](#phase-26019) · [Earlier phase 23021](../../question_series/browse/probes_erasure.md#phase-23021) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.025635198472429 | 743 | Ordinary brier. N=3053, baseline 0.1818477183, candidate 0.1562125198. |
| Ordinary midpoint, log loss | pass | 0.060433279285241 | 743 | Ordinary log. N=3053, baseline 0.5420605331, candidate 0.4816272539. |
| Sphere midpoint, Brier loss | pass | 0.028690624780699 | 743 | Sphere brier. N=3053, baseline 0.1813513825, candidate 0.1526607578. |
| Sphere midpoint, log loss | pass | 0.076101276344887 | 743 | Sphere log. N=3053, baseline 0.5402758555, candidate 0.4641745791. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3053, baseline 0.1818477183, candidate 0.1562125198. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3053, baseline 0.5402758555, candidate 0.4641745791. Score 0.076101276344887. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26022

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26020](#phase-26020) · [Earlier phase 23022](../../question_series/browse/probes_overlap.md#phase-23022) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.022882299087519 | 250 | Ordinary brier. N=1014, baseline 0.166951091, candidate 0.1440687919. |
| Ordinary midpoint, log loss | pass | 0.056366902662723 | 250 | Ordinary log. N=1014, baseline 0.5051199099, candidate 0.4487530072. |
| Sphere midpoint, Brier loss | pass | 0.024060550978882 | 250 | Sphere brier. N=1014, baseline 0.1666209244, candidate 0.1425603735. |
| Sphere midpoint, log loss | pass | 0.065678104439976 | 250 | Sphere log. N=1014, baseline 0.5033935426, candidate 0.4377154382. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1014, baseline 0.166951091, candidate 0.1440687919. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1014, baseline 0.5033935426, candidate 0.4377154382. Score 0.065678104439976. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
