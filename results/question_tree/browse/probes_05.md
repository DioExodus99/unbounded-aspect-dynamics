# Fault-tolerant follow-up questions · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 26073

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a four-or-more threshold]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23073](../../question_series/browse/probes_enrichment.md#phase-23073) · [Earlier phase 23073](../../question_series/browse/probes_enrichment.md#phase-23073) (four_fail) · Follow [26074](#phase-26074) / [26075](#phase-26075)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0091000382806021 | 754 | Cross-fitted calibration. N=4124, baseline 0.1312561526, candidate 0.1221561143. |
| Evaluation Brier loss | pass | 0.0082049382009342 | 1014 | Evaluation. N=4067, baseline 0.1295668142, candidate 0.121361876. |
| Evaluation squared angular loss | pass | 0.024612665036363 | 1014 | Evaluation angular loss. N=4067, baseline 0.3454311605, candidate 0.3208184955. |
| Weakest evaluation block, Brier loss | pass | 0.0055588978533746 | 1000 | Four block gains 0.009742274, 0.00751037, 0.005558898, 0.009922642. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a four-or-more threshold]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1312561526, candidate 0.1221561143. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a divisibility-by-three probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.009742274, 0.00751037, 0.005558898, 0.009922642. Score 0.0055588978533746. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26074 and 26075. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26074

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26073](#phase-26073) · [Earlier phase 23074](../../question_series/browse/probes_compression.md#phase-23074) (four_fail) · Follow [26076](#phase-26076)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.14473487677371 | 1014 | Clue absent 49/1030, present 195/1014; direction +1. |
| Evaluation rate difference | pass | 0.15127511371712 | 1018 | Clue absent 37/1018, present 194/1034; direction +1. |
| Matched evaluation difference | pass | 0.15016812239169 | 2052 | Matched 2052/2052 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.150292795446 | 1018 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 49/1030, present 195/1014; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.150292795446. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26076. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26075

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26073](#phase-26073) · [Earlier phase 23075](../../question_series/browse/probes_sphere.md#phase-23075) (four_pass) · Follow [26077](#phase-26077)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.2287273147613 | 1025 | Clue absent 86/1055, present 318/1025; direction +1. |
| Evaluation rate difference | pass | 0.20830278592375 | 992 | Clue absent 93/992, present 309/1023; direction +1. |
| Matched evaluation difference | pass | 0.21041219880684 | 2015 | Matched 2015/2015 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.20729472140762 | 992 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 86/1055, present 318/1025; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.20729472140762. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26077. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26076

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26074](#phase-26074) · [Earlier phase 23076](../../question_series/browse/probes_erasure.md#phase-23076) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0004758016592088 | 481 | Ordinary brier. N=2052, baseline 0.09579732864, candidate 0.09532152698. |
| Ordinary midpoint, log loss | pass | 0.0024716966827974 | 481 | Ordinary log. N=2052, baseline 0.331608825, candidate 0.3291371283. |
| Sphere midpoint, Brier loss | pass | 0.0005133805156137 | 481 | Sphere brier. N=2052, baseline 0.09568952487, candidate 0.09517614435. |
| Sphere midpoint, log loss | pass | 0.0032027779066928 | 481 | Sphere log. N=2052, baseline 0.3307286299, candidate 0.327525852. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2052, baseline 0.09579732864, candidate 0.09532152698. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an endpoint probe for zero or seven]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2052, baseline 0.3307286299, candidate 0.327525852. Score 0.0032027779066928. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26077

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26075](#phase-26075) · [Earlier phase 23077](../../question_series/browse/probes_overlap.md#phase-23077) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0016064967815104 | 508 | Ordinary brier. N=2015, baseline 0.1510788506, candidate 0.1494723538. |
| Ordinary midpoint, log loss | pass | 0.0054083663640652 | 508 | Ordinary log. N=2015, baseline 0.4718844273, candidate 0.4664760609. |
| Sphere midpoint, Brier loss | pass | 0.0017441300903224 | 508 | Sphere brier. N=2015, baseline 0.1509862833, candidate 0.1492421532. |
| Sphere midpoint, log loss | pass | 0.0063426493045812 | 508 | Sphere log. N=2015, baseline 0.4713030783, candidate 0.464960429. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2015, baseline 0.1510788506, candidate 0.1494723538. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an endpoint probe for zero or seven]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2015, baseline 0.4713030783, candidate 0.464960429. Score 0.0063426493045812. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26078

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a four-or-more threshold]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23078](../../question_series/browse/probes_enrichment.md#phase-23078) · [Earlier phase 23078](../../question_series/browse/probes_enrichment.md#phase-23078) (four_fail) · Follow [26079](#phase-26079) / [26080](#phase-26080)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.028371861862296 | 721 | Cross-fitted calibration. N=4124, baseline 0.1999988626, candidate 0.1716270007. |
| Evaluation Brier loss | pass | 0.033426344853871 | 980 | Evaluation. N=4067, baseline 0.2022322558, candidate 0.168805911. |
| Evaluation squared angular loss | pass | 0.081326005912209 | 980 | Evaluation angular loss. N=4067, baseline 0.5111350106, candidate 0.4298090047. |
| Weakest evaluation block, Brier loss | pass | 0.028093086462959 | 980 | Four block gains 0.03769426, 0.03691923, 0.03129918, 0.02809309. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a four-or-more threshold]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1999988626, candidate 0.1716270007. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an endpoint probe for zero or seven]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03769426, 0.03691923, 0.03129918, 0.02809309. Score 0.028093086462959. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26079 and 26080. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26079

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26078](#phase-26078) · [Earlier phase 23079](../../question_series/browse/probes_compression.md#phase-23079) (four_fail) · Follow [26081](#phase-26081)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.32435553168636 | 980 | Clue absent 92/980, present 445/1064; direction +1. |
| Evaluation rate difference | pass | 0.36828583173472 | 984 | Clue absent 94/1068, present 449/984; direction +1. |
| Matched evaluation difference | pass | 0.36367076415684 | 2052 | Matched 2052/2052 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.36726957157212 | 984 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 92/980, present 445/1064; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.36726957157212. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26081. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26080

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26078](#phase-26078) · [Earlier phase 23080](../../question_series/browse/probes_sphere.md#phase-23080) (mixed) · Follow [26082](#phase-26082)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.35328989764229 | 1039 | Clue absent 117/1039, present 485/1041; direction +1. |
| Evaluation rate difference | pass | 0.36754326854873 | 1007 | Clue absent 117/1008, present 487/1007; direction +1. |
| Matched evaluation difference | pass | 0.36516758101664 | 2015 | Matched 2015/2015 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.36655021988935 | 1007 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 117/1039, present 485/1041; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.36655021988935. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26082. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26081

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26079](#phase-26079) · [Earlier phase 23081](../../question_series/browse/probes_erasure.md#phase-23081) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.022752057606634 | 481 | Ordinary brier. N=2052, baseline 0.1714341131, candidate 0.1486820555. |
| Ordinary midpoint, log loss | pass | 0.054826664215231 | 481 | Ordinary log. N=2052, baseline 0.516533044, candidate 0.4617063798. |
| Sphere midpoint, Brier loss | pass | 0.024841661194854 | 481 | Sphere brier. N=2052, baseline 0.1709250473, candidate 0.1460833861. |
| Sphere midpoint, log loss | pass | 0.067687584482563 | 481 | Sphere log. N=2052, baseline 0.51445941, candidate 0.4467718255. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2052, baseline 0.1714341131, candidate 0.1486820555. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2052, baseline 0.51445941, candidate 0.4467718255. Score 0.067687584482563. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26082

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26080](#phase-26080) · [Earlier phase 23082](../../question_series/browse/probes_overlap.md#phase-23082) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.027107395965394 | 508 | Ordinary brier. N=2015, baseline 0.1853616452, candidate 0.1582542492. |
| Ordinary midpoint, log loss | pass | 0.063570268242584 | 508 | Ordinary log. N=2015, baseline 0.550174409, candidate 0.4866041407. |
| Sphere midpoint, Brier loss | pass | 0.030072139274666 | 508 | Sphere brier. N=2015, baseline 0.1849535286, candidate 0.1548813894. |
| Sphere midpoint, log loss | pass | 0.07845837654063 | 508 | Sphere log. N=2015, baseline 0.5486583816, candidate 0.4702000051. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2015, baseline 0.1853616452, candidate 0.1582542492. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2015, baseline 0.5486583816, candidate 0.4702000051. Score 0.07845837654063. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26083

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23083](../../question_series/browse/probes_enrichment.md#phase-23083) · [Earlier phase 23083](../../question_series/browse/probes_enrichment.md#phase-23083) (four_fail) · Follow [26084](#phase-26084) / [26085](#phase-26085)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0085140518943401 | 739 | Cross-fitted calibration. N=4124, baseline 0.1323062245, candidate 0.1237921726. |
| Evaluation Brier loss | pass | 0.0081792346643747 | 1009 | Evaluation. N=4067, baseline 0.1310100878, candidate 0.1228308532. |
| Evaluation squared angular loss | pass | 0.024568030144059 | 1009 | Evaluation angular loss. N=4067, baseline 0.3501148795, candidate 0.3255468493. |
| Weakest evaluation block, Brier loss | pass | 0.0055052454214847 | 1000 | Four block gains 0.009559321, 0.00808345, 0.005505245, 0.009503301. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1323062245, candidate 0.1237921726. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a divisibility-by-three probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.009559321, 0.00808345, 0.005505245, 0.009503301. Score 0.0055052454214847. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26084 and 26085. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26084

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26083](#phase-26083) · [Earlier phase 23084](../../question_series/browse/probes_compression.md#phase-23084) (four_fail) · Follow [26086](#phase-26086)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.174242492662 | 1030 | Clue absent 59/1075, present 236/1030; direction +1. |
| Evaluation rate difference | pass | 0.15873778664411 | 973 | Clue absent 52/973, present 216/1018; direction +1. |
| Matched evaluation difference | pass | 0.15555067743248 | 1991 | Matched 1991/1991 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.15771003741492 | 973 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 59/1075, present 236/1030; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.15771003741492. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26086. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26085

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26083](#phase-26083) · [Earlier phase 23085](../../question_series/browse/probes_sphere.md#phase-23085) (mixed) · Follow [26087](#phase-26087)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.19928171211571 | 1009 | Clue absent 76/1010, present 277/1009; direction +1. |
| Evaluation rate difference | pass | 0.20101016944748 | 1037 | Clue absent 78/1037, present 287/1039; direction +1. |
| Matched evaluation difference | pass | 0.20332187752446 | 2076 | Matched 2076/2076 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.20004584929319 | 1037 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 76/1010, present 277/1009; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.20004584929319. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26087. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26086

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26084](#phase-26084) · [Earlier phase 23086](../../question_series/browse/probes_erasure.md#phase-23086) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00091607880153304 | 514 | Ordinary brier. N=1991, baseline 0.1115344872, candidate 0.1106184084. |
| Ordinary midpoint, log loss | pass | 0.0030695780109897 | 514 | Ordinary log. N=1991, baseline 0.3738075488, candidate 0.3707379708. |
| Sphere midpoint, Brier loss | pass | 0.00088714992128343 | 514 | Sphere brier. N=1991, baseline 0.1114161249, candidate 0.110528975. |
| Sphere midpoint, log loss | pass | 0.0031082314274197 | 514 | Sphere log. N=1991, baseline 0.3729731846, candidate 0.3698649532. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1991, baseline 0.1115344872, candidate 0.1106184084. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1991, baseline 0.3729731846, candidate 0.3698649532. Score 0.0031082314274197. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26087

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26085](#phase-26085) · [Earlier phase 23087](../../question_series/browse/probes_overlap.md#phase-23087) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0021617625334928 | 487 | Ordinary brier. N=2076, baseline 0.137379708, candidate 0.1352179454. |
| Ordinary midpoint, log loss | pass | 0.0065423821077798 | 487 | Ordinary log. N=2076, baseline 0.438455063, candidate 0.4319126809. |
| Sphere midpoint, Brier loss | pass | 0.0021644372557346 | 487 | Sphere brier. N=2076, baseline 0.137272606, candidate 0.1351081688. |
| Sphere midpoint, log loss | pass | 0.0069162370953099 | 487 | Sphere log. N=2076, baseline 0.4377756662, candidate 0.4308594291. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2076, baseline 0.137379708, candidate 0.1352179454. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2076, baseline 0.4377756662, candidate 0.4308594291. Score 0.0069162370953099. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26088

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23088](../../question_series/browse/probes_enrichment.md#phase-23088) · [Earlier phase 23088](../../question_series/browse/probes_enrichment.md#phase-23088) (four_fail) · Follow [26089](#phase-26089) / [26090](#phase-26090)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.02863117656298 | 740 | Cross-fitted calibration. N=4124, baseline 0.1998991744, candidate 0.1712679978. |
| Evaluation Brier loss | pass | 0.03325854393571 | 1003 | Evaluation. N=4067, baseline 0.2025021647, candidate 0.1692436208. |
| Evaluation squared angular loss | pass | 0.081110260131499 | 1003 | Evaluation angular loss. N=4067, baseline 0.511783255, candidate 0.4306729948. |
| Weakest evaluation block, Brier loss | pass | 0.027513155211408 | 1000 | Four block gains 0.0376076, 0.03691601, 0.03132011, 0.02751316. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1998991744, candidate 0.1712679978. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an endpoint probe for zero or seven]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0376076, 0.03691601, 0.03132011, 0.02751316. Score 0.027513155211408. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26089 and 26090. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26089

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26088](#phase-26088) · [Earlier phase 23089](../../question_series/browse/probes_compression.md#phase-23089) (four_fail) · Follow [26091](#phase-26091)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.31591415225989 | 1016 | Clue absent 97/1016, present 448/1089; direction +1. |
| Evaluation rate difference | pass | 0.37509902110564 | 959 | Clue absent 95/1032, present 448/959; direction +1. |
| Matched evaluation difference | pass | 0.36544796789767 | 1991 | Matched 1991/1991 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.37405626823807 | 959 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 97/1016, present 448/1089; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.37405626823807. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26091. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26090

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26088](#phase-26088) · [Earlier phase 23090](../../question_series/browse/probes_sphere.md#phase-23090) (mixed) · Follow [26092](#phase-26092)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.36274444383385 | 1003 | Clue absent 112/1003, present 482/1016; direction +1. |
| Evaluation rate difference | pass | 0.36175710594315 | 1032 | Clue absent 116/1044, present 488/1032; direction +1. |
| Matched evaluation difference | pass | 0.36568354109964 | 2076 | Matched 2076/2076 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.36078811369509 | 1032 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 112/1003, present 482/1016; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.36078811369509. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26092. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26091

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26089](#phase-26089) · [Earlier phase 23091](../../question_series/browse/probes_erasure.md#phase-23091) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.02660915016219 | 499 | Ordinary brier. N=1991, baseline 0.1753800603, candidate 0.1487709102. |
| Ordinary midpoint, log loss | pass | 0.063760751691205 | 499 | Ordinary log. N=1991, baseline 0.5251504899, candidate 0.4613897382. |
| Sphere midpoint, Brier loss | pass | 0.028648398896076 | 499 | Sphere brier. N=1991, baseline 0.1749943872, candidate 0.1463459883. |
| Sphere midpoint, log loss | pass | 0.076567931809102 | 499 | Sphere log. N=1991, baseline 0.5234569333, candidate 0.4468890015. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1991, baseline 0.1753800603, candidate 0.1487709102. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1991, baseline 0.5234569333, candidate 0.4468890015. Score 0.076567931809102. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26092

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26090](#phase-26090) · [Earlier phase 23092](../../question_series/browse/probes_overlap.md#phase-23092) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.023368911883879 | 499 | Ordinary brier. N=2076, baseline 0.1817357265, candidate 0.1583668146. |
| Ordinary midpoint, log loss | pass | 0.055263771614461 | 499 | Ordinary log. N=2076, baseline 0.5424556844, candidate 0.4871919128. |
| Sphere midpoint, Brier loss | pass | 0.026335118841798 | 499 | Sphere brier. N=2076, baseline 0.1811935849, candidate 0.154858466. |
| Sphere midpoint, log loss | pass | 0.070155389226825 | 499 | Sphere log. N=2076, baseline 0.5405708129, candidate 0.4704154237. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2076, baseline 0.1817357265, candidate 0.1583668146. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2076, baseline 0.5405708129, candidate 0.4704154237. Score 0.070155389226825. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26093

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23093](../../question_series/browse/probes_enrichment.md#phase-23093) · [Earlier phase 23093](../../question_series/browse/probes_enrichment.md#phase-23093) (four_fail) · Follow [26094](#phase-26094) / [26095](#phase-26095)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0024833793163942 | 731 | Cross-fitted calibration. N=4124, baseline 0.129240771, candidate 0.1267573917. |
| Evaluation Brier loss | pass | 0.0017614288556397 | 1013 | Evaluation. N=4067, baseline 0.1282600437, candidate 0.1264986148. |
| Evaluation squared angular loss | pass | 0.0057696229647446 | 1013 | Evaluation angular loss. N=4067, baseline 0.3407428794, candidate 0.3349732565. |
| Weakest evaluation block, Brier loss | pass | 0.0013601734734824 | 1000 | Four block gains 0.002229984, 0.001360173, 0.001530882, 0.001918495. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.129240771, candidate 0.1267573917. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a four-or-more threshold]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.002229984, 0.001360173, 0.001530882, 0.001918495. Score 0.0013601734734824. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26094 and 26095. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26094

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26093](#phase-26093) · [Earlier phase 23094](../../question_series/browse/probes_compression.md#phase-23094) (four_fail) · Follow [26096](#phase-26096)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.050405480917789 | 1013 | Clue absent 73/1013, present 127/1037; direction +1. |
| Evaluation rate difference | fail | 0.051222064536476 | 1011 | Clue absent 77/1035, present 127/1011; direction +1. |
| Matched evaluation difference | fail | 0.051855235500921 | 2046 | Matched 2046/2046 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.050232944852994 | 1011 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 73/1013, present 127/1037; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a four-or-more threshold], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.050232944852994. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 26096. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 26095

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26093](#phase-26093) · [Earlier phase 23095](../../question_series/browse/probes_sphere.md#phase-23095) (four_pass) · Follow [26097](#phase-26097)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13292490589058 | 1032 | Clue absent 154/1032, present 294/1042; direction +1. |
| Evaluation rate difference | pass | 0.10976015826225 | 1006 | Clue absent 160/1015, present 269/1006; direction +1. |
| Matched evaluation difference | pass | 0.11375537104348 | 2021 | Matched 2021/2021 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.10876612247696 | 1006 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 154/1032, present 294/1042; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a four-or-more threshold], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.10876612247696. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26097. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26096

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26094](#phase-26094) · [Earlier phase 23096](../../question_series/browse/probes_erasure.md#phase-23096) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0010637063373896 | 1007 | Ordinary brier. N=2046, baseline 0.08928368974, candidate 0.0882199834. |
| Ordinary midpoint, log loss | pass | 0.0061157555967647 | 1007 | Ordinary log. N=2046, baseline 0.3217122525, candidate 0.315596497. |
| Sphere midpoint, Brier loss | pass | 0.001072356323359 | 1007 | Sphere brier. N=2046, baseline 0.08928393181, candidate 0.08821157549. |
| Sphere midpoint, log loss | pass | 0.006236036970644 | 1007 | Sphere log. N=2046, baseline 0.3217074195, candidate 0.3154713825. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2046, baseline 0.08928368974, candidate 0.0882199834. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an endpoint probe for zero or seven]. Third clue [a four-or-more threshold]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2046, baseline 0.3217074195, candidate 0.3154713825. Score 0.006236036970644. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26097

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26095](#phase-26095) · [Earlier phase 23097](../../question_series/browse/probes_overlap.md#phase-23097) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0011950814137693 | 511 | Ordinary brier. N=2021, baseline 0.1646836327, candidate 0.1634885513. |
| Ordinary midpoint, log loss | pass | 0.0033720131000617 | 511 | Ordinary log. N=2021, baseline 0.5094080659, candidate 0.5060360528. |
| Sphere midpoint, Brier loss | pass | 0.0011854317427715 | 511 | Sphere brier. N=2021, baseline 0.164667852, candidate 0.1634824202. |
| Sphere midpoint, log loss | pass | 0.0033741181040225 | 511 | Sphere log. N=2021, baseline 0.5093458623, candidate 0.5059717442. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2021, baseline 0.1646836327, candidate 0.1634885513. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a central-band probe for counts two through five]. Third clue [a four-or-more threshold]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2021, baseline 0.5093458623, candidate 0.5059717442. Score 0.0033741181040225. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26098

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23098](../../question_series/browse/probes_enrichment.md#phase-23098) · [Earlier phase 23098](../../question_series/browse/probes_enrichment.md#phase-23098) (four_fail) · Follow [26099](#phase-26099) / [26100](#phase-26100)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.031362002791387 | 723 | Cross-fitted calibration. N=4124, baseline 0.1978585247, candidate 0.1664965219. |
| Evaluation Brier loss | pass | 0.036420256290428 | 1007 | Evaluation. N=4067, baseline 0.200060188, candidate 0.1636399318. |
| Evaluation squared angular loss | pass | 0.09695409668483 | 1007 | Evaluation angular loss. N=4067, baseline 0.5058127308, candidate 0.4088586341. |
| Weakest evaluation block, Brier loss | pass | 0.033154670292942 | 1000 | Four block gains 0.03944085, 0.04007666, 0.03319288, 0.03315467. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1978585247, candidate 0.1664965219. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an endpoint probe for zero or seven]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03944085, 0.04007666, 0.03319288, 0.03315467. Score 0.033154670292942. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26099 and 26100. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26099

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26098](#phase-26098) · [Earlier phase 23099](../../question_series/browse/probes_compression.md#phase-23099) (four_fail) · Follow [26101](#phase-26101)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.44678811121764 | 1007 | Clue absent 0/1007, present 466/1043; direction +1. |
| Evaluation rate difference | pass | 0.47363184079602 | 1005 | Clue absent 0/1041, present 476/1005; direction +1. |
| Matched evaluation difference | pass | 0.47306910569106 | 2046 | Matched 2046/2046 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.4726368159204 | 1005 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/1007, present 466/1043; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.4726368159204. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26101. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26100

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26098](#phase-26098) · [Earlier phase 23100](../../question_series/browse/probes_sphere.md#phase-23100) (mixed) · Follow [26102](#phase-26102)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23038974862851 | 1012 | Clue absent 209/1012, present 464/1062; direction +1. |
| Evaluation rate difference | pass | 0.26266670586275 | 986 | Clue absent 211/1035, present 460/986; direction +1. |
| Matched evaluation difference | pass | 0.2649368661973 | 2021 | Matched 2021/2021 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.26165250707979 | 986 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 209/1012, present 464/1062; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.26165250707979. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26102. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26101

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26099](#phase-26099) · [Earlier phase 23101](../../question_series/browse/probes_erasure.md#phase-23101) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0001132526909135 | 502 | Ordinary brier. N=2046, baseline 0.1382187696, candidate 0.1383320223. |
| Ordinary midpoint, log loss | fail | -0.00037267883119951 | 502 | Ordinary log. N=2046, baseline 0.4208313972, candidate 0.421204076. |
| Sphere midpoint, Brier loss | fail | -0.0002317404829259 | 502 | Sphere brier. N=2046, baseline 0.1344497683, candidate 0.1346815088. |
| Sphere midpoint, log loss | fail | -0.0014646876125486 | 502 | Sphere log. N=2046, baseline 0.3953822438, candidate 0.3968469314. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2046, baseline 0.1382187696, candidate 0.1383320223. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2046, baseline 0.3953822438, candidate 0.3968469314. Score -0.0014646876125486. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 26102

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26100](#phase-26100) · [Earlier phase 23102](../../question_series/browse/probes_overlap.md#phase-23102) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00033664324170687 | 496 | Ordinary brier. N=2021, baseline 0.2100881396, candidate 0.2097514964. |
| Ordinary midpoint, log loss | pass | 0.00078856755710621 | 496 | Ordinary log. N=2021, baseline 0.6088043578, candidate 0.6080157902. |
| Sphere midpoint, Brier loss | pass | 0.00035039087631464 | 496 | Sphere brier. N=2021, baseline 0.2100239757, candidate 0.2096735848. |
| Sphere midpoint, log loss | pass | 0.00083477252277198 | 496 | Sphere log. N=2021, baseline 0.6086091076, candidate 0.6077743351. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2021, baseline 0.2100881396, candidate 0.2097514964. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2021, baseline 0.6086091076, candidate 0.6077743351. Score 0.00083477252277198. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26103

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23103](../../question_series/browse/probes_enrichment.md#phase-23103) · [Earlier phase 23103](../../question_series/browse/probes_enrichment.md#phase-23103) (four_fail) · Follow [26104](#phase-26104) / [26105](#phase-26105)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0087556760841489 | 749 | Cross-fitted calibration. N=4124, baseline 0.1321734521, candidate 0.123417776. |
| Evaluation Brier loss | pass | 0.0081255698297981 | 1013 | Evaluation. N=4067, baseline 0.1311554316, candidate 0.1230298617. |
| Evaluation squared angular loss | pass | 0.025164247468709 | 1013 | Evaluation angular loss. N=4067, baseline 0.3498199946, candidate 0.3246557472. |
| Weakest evaluation block, Brier loss | pass | 0.0054279689321465 | 1000 | Four block gains 0.00935266, 0.008198661, 0.005427969, 0.009456235. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1321734521, candidate 0.123417776. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a divisibility-by-three probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.00935266, 0.008198661, 0.005427969, 0.009456235. Score 0.0054279689321465. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26104 and 26105. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26104

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26103](#phase-26103) · [Earlier phase 23104](../../question_series/browse/probes_compression.md#phase-23104) (four_fail) · Follow [26106](#phase-26106)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.21210552368585 | 1013 | Clue absent 30/1043, present 244/1013; direction +1. |
| Evaluation rate difference | pass | 0.1959766385464 | 1005 | Clue absent 39/1005, present 243/1035; direction +1. |
| Matched evaluation difference | pass | 0.19627064882817 | 2040 | Matched 2040/2040 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.19498161367078 | 1005 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 30/1043, present 244/1013; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.19498161367078. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26106. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26105

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26103](#phase-26103) · [Earlier phase 23105](../../question_series/browse/probes_sphere.md#phase-23105) (mixed) · Follow [26107](#phase-26107)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16141548154883 | 1026 | Clue absent 105/1042, present 269/1026; direction +1. |
| Evaluation rate difference | pass | 0.16385586743387 | 1005 | Clue absent 91/1005, present 260/1022; direction +1. |
| Matched evaluation difference | pass | 0.16845962334116 | 2027 | Matched 2027/2027 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.16286084255825 | 1005 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 105/1042, present 269/1026; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.16286084255825. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26107. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26106

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26104](#phase-26104) · [Earlier phase 23106](../../question_series/browse/probes_erasure.md#phase-23106) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0010297516611954 | 491 | Ordinary brier. N=2040, baseline 0.1115621165, candidate 0.1105323648. |
| Ordinary midpoint, log loss | pass | 0.0033878404911158 | 491 | Ordinary log. N=2040, baseline 0.368186585, candidate 0.3647987445. |
| Sphere midpoint, Brier loss | pass | 0.00099068474586039 | 491 | Sphere brier. N=2040, baseline 0.1113869031, candidate 0.1103962184. |
| Sphere midpoint, log loss | pass | 0.0036499566685726 | 491 | Sphere log. N=2040, baseline 0.3663878868, candidate 0.3627379301. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2040, baseline 0.1115621165, candidate 0.1105323648. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2040, baseline 0.3663878868, candidate 0.3627379301. Score 0.0036499566685726. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26107

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26105](#phase-26105) · [Earlier phase 23107](../../question_series/browse/probes_overlap.md#phase-23107) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0019801705990332 | 506 | Ordinary brier. N=2027, baseline 0.1382702765, candidate 0.1362901059. |
| Ordinary midpoint, log loss | pass | 0.0060348990145616 | 506 | Ordinary log. N=2027, baseline 0.4439451313, candidate 0.4379102323. |
| Sphere midpoint, Brier loss | pass | 0.0019829679570301 | 506 | Sphere brier. N=2027, baseline 0.1381974187, candidate 0.1362144507. |
| Sphere midpoint, log loss | pass | 0.0062199258892344 | 506 | Sphere log. N=2027, baseline 0.4435853954, candidate 0.4373654695. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2027, baseline 0.1382702765, candidate 0.1362901059. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2027, baseline 0.4435853954, candidate 0.4373654695. Score 0.0062199258892344. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26108

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23108](../../question_series/browse/probes_enrichment.md#phase-23108) · [Earlier phase 23108](../../question_series/browse/probes_enrichment.md#phase-23108) (four_fail) · Follow [26109](#phase-26109) / [26110](#phase-26110)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.030625965519549 | 749 | Cross-fitted calibration. N=4124, baseline 0.1968558769, candidate 0.1662299114. |
| Evaluation Brier loss | pass | 0.031890225197283 | 1013 | Evaluation. N=4067, baseline 0.1996085099, candidate 0.1677182847. |
| Evaluation squared angular loss | pass | 0.085086142883777 | 1013 | Evaluation angular loss. N=4067, baseline 0.5043064942, candidate 0.4192203513. |
| Weakest evaluation block, Brier loss | pass | 0.026649660759623 | 1000 | Four block gains 0.03908553, 0.02873472, 0.02664966, 0.03305989. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1968558769, candidate 0.1662299114. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a divisibility-by-three probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03908553, 0.02873472, 0.02664966, 0.03305989. Score 0.026649660759623. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26109 and 26110. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26109

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26108](#phase-26108) · [Earlier phase 23109](../../question_series/browse/probes_compression.md#phase-23109) (four_fail) · Follow [26111](#phase-26111)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.43928923988154 | 1013 | Clue absent 0/1043, present 445/1013; direction +1. |
| Evaluation rate difference | pass | 0.44927536231884 | 1005 | Clue absent 0/1005, present 465/1035; direction +1. |
| Matched evaluation difference | pass | 0.4501558989852 | 2040 | Matched 2040/2040 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.44828033744322 | 1005 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/1043, present 445/1013; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.44828033744322. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26111. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26110

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26108](#phase-26108) · [Earlier phase 23110](../../question_series/browse/probes_sphere.md#phase-23110) (mixed) · Follow [26112](#phase-26112)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23151234879692 | 1026 | Clue absent 230/1042, present 464/1026; direction +1. |
| Evaluation rate difference | pass | 0.22920232497006 | 1005 | Clue absent 222/1005, present 460/1022; direction +1. |
| Matched evaluation difference | pass | 0.2320130829221 | 2027 | Matched 2027/2027 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.22820730009444 | 1005 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 230/1042, present 464/1026; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.22820730009444. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26112. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26111

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26109](#phase-26109) · [Earlier phase 23111](../../question_series/browse/probes_erasure.md#phase-23111) (mixed)

**Conclusion** · Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss. Failed — Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 8.8830107130289e-05 | 491 | Ordinary brier. N=2040, baseline 0.1388019203, candidate 0.1387130902. |
| Ordinary midpoint, log loss | pass | 7.4839704374441e-05 | 491 | Ordinary log. N=2040, baseline 0.4217671273, candidate 0.4216922876. |
| Sphere midpoint, Brier loss | fail | -2.5245859271161e-05 | 491 | Sphere brier. N=2040, baseline 0.1355734628, candidate 0.1355987086. |
| Sphere midpoint, log loss | fail | -0.00095623990403493 | 491 | Sphere log. N=2040, baseline 0.3985006101, candidate 0.39945685. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss. Failed — Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=2040, baseline 0.1388019203, candidate 0.1387130902. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2040, baseline 0.3985006101, candidate 0.39945685. Score -0.00095623990403493. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 36. Equivalent UAD sphere point (0.8, 0, -0.6).

## Phase 26112

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26110](#phase-26110) · [Earlier phase 23112](../../question_series/browse/probes_overlap.md#phase-23112) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00028244897043586 | 494 | Ordinary brier. N=2027, baseline 0.2133450448, candidate 0.2130625958. |
| Ordinary midpoint, log loss | pass | 0.00067864214293845 | 494 | Ordinary log. N=2027, baseline 0.6163172322, candidate 0.6156385901. |
| Sphere midpoint, Brier loss | pass | 0.00029922540742164 | 494 | Sphere brier. N=2027, baseline 0.2132851991, candidate 0.2129859737. |
| Sphere midpoint, log loss | pass | 0.00072631529988021 | 494 | Sphere log. N=2027, baseline 0.6161505809, candidate 0.6154242656. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2027, baseline 0.2133450448, candidate 0.2130625958. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a central-band probe for counts two through five]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2027, baseline 0.6161505809, candidate 0.6154242656. Score 0.00072631529988021. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26113

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23113](../../question_series/browse/probes_enrichment.md#phase-23113) · [Earlier phase 23113](../../question_series/browse/probes_enrichment.md#phase-23113) (four_fail) · Follow [26114](#phase-26114) / [26115](#phase-26115)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.015677125013599 | 741 | Cross-fitted calibration. N=4124, baseline 0.1325371778, candidate 0.1168600528. |
| Evaluation Brier loss | pass | 0.014513121370125 | 1025 | Evaluation. N=4067, baseline 0.1313282735, candidate 0.1168151521. |
| Evaluation squared angular loss | pass | 0.046935138232373 | 1025 | Evaluation angular loss. N=4067, baseline 0.3506755783, candidate 0.30374044. |
| Weakest evaluation block, Brier loss | pass | 0.012359596172352 | 1000 | Four block gains 0.01637127, 0.01527985, 0.0123596, 0.01407212. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1325371778, candidate 0.1168600528. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01637127, 0.01527985, 0.0123596, 0.01407212. Score 0.012359596172352. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26114 and 26115. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26114

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26113](#phase-26113) · [Earlier phase 23114](../../question_series/browse/probes_compression.md#phase-23114) (four_fail) · Follow [26116](#phase-26116)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23132200816172 | 1025 | Clue absent 36/1028, present 273/1025; direction +1. |
| Evaluation rate difference | pass | 0.21396411937209 | 1020 | Clue absent 39/1020, present 258/1023; direction +1. |
| Matched evaluation difference | pass | 0.21440975100203 | 2043 | Matched 2043/2043 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21298372721523 | 1020 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 36/1028, present 273/1025; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21298372721523. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26116. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26115

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26113](#phase-26113) · [Earlier phase 23115](../../question_series/browse/probes_sphere.md#phase-23115) (mixed) · Follow [26117](#phase-26117)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.26807442988388 | 1025 | Clue absent 29/1025, present 310/1046; direction +1. |
| Evaluation rate difference | pass | 0.26615262625434 | 1002 | Clue absent 35/1022, present 301/1002; direction +1. |
| Matched evaluation difference | pass | 0.27034065640674 | 2024 | Matched 2024/2024 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.26515462226232 | 1002 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 29/1025, present 310/1046; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.26515462226232. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26117. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26116

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26114](#phase-26114) · [Earlier phase 23116](../../question_series/browse/probes_erasure.md#phase-23116) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0090152864234934 | 501 | Ordinary brier. N=2043, baseline 0.1152478926, candidate 0.1062326062. |
| Ordinary midpoint, log loss | pass | 0.028536858500862 | 501 | Ordinary log. N=2043, baseline 0.3777675093, candidate 0.3492306508. |
| Sphere midpoint, Brier loss | pass | 0.009024231153135 | 501 | Sphere brier. N=2043, baseline 0.1149297463, candidate 0.1059055151. |
| Sphere midpoint, log loss | pass | 0.032810961975367 | 501 | Sphere log. N=2043, baseline 0.3753652583, candidate 0.3425542964. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2043, baseline 0.1152478926, candidate 0.1062326062. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2043, baseline 0.3753652583, candidate 0.3425542964. Score 0.032810961975367. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26117

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26115](#phase-26115) · [Earlier phase 23117](../../question_series/browse/probes_overlap.md#phase-23117) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0082171423490757 | 502 | Ordinary brier. N=2024, baseline 0.1251253282, candidate 0.1169081858. |
| Ordinary midpoint, log loss | pass | 0.023136715840868 | 502 | Ordinary log. N=2024, baseline 0.3988932686, candidate 0.3757565528. |
| Sphere midpoint, Brier loss | pass | 0.0082417047224015 | 502 | Sphere brier. N=2024, baseline 0.1246633227, candidate 0.116421618. |
| Sphere midpoint, log loss | pass | 0.027227266063906 | 502 | Sphere log. N=2024, baseline 0.39527376, candidate 0.368046494. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2024, baseline 0.1251253282, candidate 0.1169081858. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2024, baseline 0.39527376, candidate 0.368046494. Score 0.027227266063906. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26118

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 23118](../../question_series/browse/probes_enrichment.md#phase-23118) · [Earlier phase 23118](../../question_series/browse/probes_enrichment.md#phase-23118) (mixed) · Follow [26119](#phase-26119) / [26120](#phase-26120)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.028506376579507 | 735 | Cross-fitted calibration. N=4124, baseline 0.2000653835, candidate 0.1715590069. |
| Evaluation Brier loss | pass | 0.033511468619608 | 1007 | Evaluation. N=4067, baseline 0.202559206, candidate 0.1690477374. |
| Evaluation squared angular loss | pass | 0.081214017845383 | 1007 | Evaluation angular loss. N=4067, baseline 0.5118712124, candidate 0.4306571945. |
| Weakest evaluation block, Brier loss | pass | 0.028328351184928 | 1000 | Four block gains 0.03759055, 0.03717348, 0.03124487, 0.02832835. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.2000653835, candidate 0.1715590069. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an endpoint probe for zero or seven]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03759055, 0.03717348, 0.03124487, 0.02832835. Score 0.028328351184928. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26119 and 26120. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26119

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26118](#phase-26118) · [Earlier phase 23119](../../question_series/browse/probes_compression.md#phase-23119) (mixed) · Follow [26121](#phase-26121)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.33497074491311 | 1012 | Clue absent 115/1012, present 467/1041; direction +1. |
| Evaluation rate difference | pass | 0.38011046228524 | 1007 | Clue absent 99/1036, present 479/1007; direction +1. |
| Matched evaluation difference | pass | 0.37801099047113 | 2043 | Matched 2043/2043 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.37911741362585 | 1007 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 115/1012, present 467/1041; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.37911741362585. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26121. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26120

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 26118](#phase-26118) · [Earlier phase 23120](../../question_series/browse/probes_sphere.md#phase-23120) (mixed) · Follow [26122](#phase-26122)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.34180380195772 | 1007 | Clue absent 94/1007, present 463/1064; direction +1. |
| Evaluation rate difference | pass | 0.35673858661664 | 984 | Clue absent 112/1040, present 457/984; direction +1. |
| Matched evaluation difference | pass | 0.35288617886179 | 2024 | Matched 2024/2024 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.35572232645403 | 984 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 94/1007, present 463/1064; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.35572232645403. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 26122. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26121

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26119](#phase-26119) · [Earlier phase 23121](../../question_series/browse/probes_erasure.md#phase-23121) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.024407597121854 | 500 | Ordinary brier. N=2043, baseline 0.1780818036, candidate 0.1536742065. |
| Ordinary midpoint, log loss | pass | 0.057694784732027 | 500 | Ordinary log. N=2043, baseline 0.5333440288, candidate 0.4756492441. |
| Sphere midpoint, Brier loss | pass | 0.027087760670805 | 500 | Sphere brier. N=2043, baseline 0.1775693542, candidate 0.1504815935. |
| Sphere midpoint, log loss | pass | 0.071992294630143 | 500 | Sphere log. N=2043, baseline 0.5314879369, candidate 0.4594956423. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2043, baseline 0.1780818036, candidate 0.1536742065. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2043, baseline 0.5314879369, candidate 0.4594956423. Score 0.071992294630143. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 26122

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 26120](#phase-26120) · [Earlier phase 23122](../../question_series/browse/probes_overlap.md#phase-23122) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.025211544447025 | 499 | Ordinary brier. N=2024, baseline 0.1792256832, candidate 0.1540141388. |
| Ordinary midpoint, log loss | pass | 0.060288237522297 | 499 | Ordinary log. N=2024, baseline 0.5349239866, candidate 0.4746357491. |
| Sphere midpoint, Brier loss | pass | 0.027573347817383 | 499 | Sphere brier. N=2024, baseline 0.17884281, candidate 0.1512694622. |
| Sphere midpoint, log loss | pass | 0.073812980235604 | 499 | Sphere log. N=2024, baseline 0.5332964329, candidate 0.4594834526. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2024, baseline 0.1792256832, candidate 0.1540141388. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2024, baseline 0.5332964329, candidate 0.4594834526. Score 0.073812980235604. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
