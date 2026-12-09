# Fault-tolerant follow-up questions · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25873

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a four-or-more threshold]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22873](../../question_series/browse/probes_enrichment.md#phase-22873) · [Earlier phase 22873](../../question_series/browse/probes_enrichment.md#phase-22873) (four_pass) · Follow [25874](#phase-25874) / [25875](#phase-25875)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.012308588971747 | 381 | Cross-fitted calibration. N=4124, baseline 0.1184114835, candidate 0.1061028946. |
| Evaluation Brier loss | pass | 0.010538870014224 | 526 | Evaluation. N=4067, baseline 0.1173840231, candidate 0.1068451531. |
| Evaluation squared angular loss | pass | 0.028857820490374 | 526 | Evaluation angular loss. N=4067, baseline 0.310647948, candidate 0.2817901275. |
| Weakest evaluation block, Brier loss | pass | 0.0085212960626173 | 526 | Four block gains 0.01134335, 0.008521296, 0.008652821, 0.01348478. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a four-or-more threshold]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1184114835, candidate 0.1061028946. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a divisibility-by-three probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01134335, 0.008521296, 0.008652821, 0.01348478. Score 0.0085212960626173. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25874 and 25875. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25874

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25873](#phase-25873) · [Earlier phase 22874](../../question_series/browse/probes_compression.md#phase-22874) (four_fail) · Follow [25876](#phase-25876)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.39437666394903 | 526 | Clue absent 86/526, present 294/527; direction +1. |
| Evaluation rate difference | pass | 0.35450049695765 | 497 | Clue absent 93/498, present 269/497; direction +1. |
| Matched evaluation difference | pass | 0.36051386451913 | 995 | Matched 995/995 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.35248842452304 | 497 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 86/526, present 294/527; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.35248842452304. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25876. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25875

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25873](#phase-25873) · [Earlier phase 22875](../../question_series/browse/probes_sphere.md#phase-22875) (four_fail) · Follow [25877](#phase-25877)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11341086573607 | 1512 | Clue absent 49/1559, present 219/1512; direction +1. |
| Evaluation rate difference | pass | 0.1255291005291 | 1512 | Clue absent 37/1512, present 234/1560; direction +1. |
| Matched evaluation difference | pass | 0.12379723148434 | 3072 | Matched 3072/3072 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.12486772486772 | 1512 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 49/1559, present 219/1512; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.12486772486772. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25877. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25876

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25874](#phase-25874) · [Earlier phase 22876](../../question_series/browse/probes_erasure.md#phase-22876) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0045943082016702 | 257 | Ordinary brier. N=995, baseline 0.206262015, candidate 0.2016677068. |
| Ordinary midpoint, log loss | pass | 0.01120671484947 | 257 | Ordinary log. N=995, baseline 0.6001978514, candidate 0.5889911366. |
| Sphere midpoint, Brier loss | pass | 0.0052331905825565 | 257 | Sphere brier. N=995, baseline 0.2058724756, candidate 0.200639285. |
| Sphere midpoint, log loss | pass | 0.01318735426017 | 257 | Sphere log. N=995, baseline 0.5991447199, candidate 0.5859573656. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=995, baseline 0.206262015, candidate 0.2016677068. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an endpoint probe for zero or seven]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=995, baseline 0.5991447199, candidate 0.5859573656. Score 0.01318735426017. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25877

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25875](#phase-25875) · [Earlier phase 22877](../../question_series/browse/probes_overlap.md#phase-22877) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00038294117236798 | 746 | Ordinary brier. N=3072, baseline 0.07768066158, candidate 0.0772977204. |
| Ordinary midpoint, log loss | pass | 0.0021958592651704 | 746 | Ordinary log. N=3072, baseline 0.280727733, candidate 0.2785318737. |
| Sphere midpoint, Brier loss | pass | 0.0003808249849462 | 746 | Sphere brier. N=3072, baseline 0.07762920736, candidate 0.07724838238. |
| Sphere midpoint, log loss | pass | 0.0026303769283526 | 746 | Sphere log. N=3072, baseline 0.2800199802, candidate 0.2773896033. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3072, baseline 0.07768066158, candidate 0.0772977204. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an endpoint probe for zero or seven]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3072, baseline 0.2800199802, candidate 0.2773896033. Score 0.0026303769283526. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25878

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a four-or-more threshold]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22878](../../question_series/browse/probes_enrichment.md#phase-22878) · [Earlier phase 22878](../../question_series/browse/probes_enrichment.md#phase-22878) (four_pass) · Follow [25879](#phase-25879) / [25880](#phase-25880)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.029861964867433 | 375 | Cross-fitted calibration. N=4124, baseline 0.1875912914, candidate 0.1577293266. |
| Evaluation Brier loss | pass | 0.034785455756514 | 516 | Evaluation. N=4067, baseline 0.1908353769, candidate 0.1560499211. |
| Evaluation squared angular loss | pass | 0.085180374045019 | 516 | Evaluation angular loss. N=4067, baseline 0.4834726638, candidate 0.3982922898. |
| Weakest evaluation block, Brier loss | pass | 0.030578973461274 | 516 | Four block gains 0.03872057, 0.03836275, 0.03171789, 0.03057897. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a four-or-more threshold]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1875912914, candidate 0.1577293266. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an endpoint probe for zero or seven]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03872057, 0.03836275, 0.03171789, 0.03057897. Score 0.030578973461274. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25879 and 25880. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25879

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25878](#phase-25878) · [Earlier phase 22879](../../question_series/browse/probes_compression.md#phase-22879) (four_fail) · Follow [25881](#phase-25881)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.4753042310857 | 516 | Clue absent 117/516, present 377/537; direction +1. |
| Evaluation rate difference | pass | 0.4945310352633 | 487 | Clue absent 117/508, present 353/487; direction +1. |
| Matched evaluation difference | pass | 0.49269371385864 | 995 | Matched 995/995 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.49247764717295 | 487 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 117/516, present 377/537; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.49247764717295. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25881. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25880

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25878](#phase-25878) · [Earlier phase 22880](../../question_series/browse/probes_sphere.md#phase-22880) (four_fail) · Follow [25882](#phase-25882)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.29146765991826 | 1503 | Clue absent 92/1503, present 553/1568; direction +1. |
| Evaluation rate difference | pass | 0.32768399913157 | 1504 | Clue absent 94/1568, present 583/1504; direction +1. |
| Matched evaluation difference | pass | 0.32314205354565 | 3072 | Matched 3072/3072 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.32701910551455 | 1504 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 92/1503, present 553/1568; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.32701910551455. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25882. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25881

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25879](#phase-25879) · [Earlier phase 22881](../../question_series/browse/probes_erasure.md#phase-22881) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.04221419064424 | 257 | Ordinary brier. N=995, baseline 0.2047352991, candidate 0.1625211084. |
| Ordinary midpoint, log loss | pass | 0.095706662602178 | 257 | Ordinary log. N=995, baseline 0.6007873711, candidate 0.5050807085. |
| Sphere midpoint, Brier loss | pass | 0.054366948564366 | 257 | Sphere brier. N=995, baseline 0.2037890069, candidate 0.1494220584. |
| Sphere midpoint, log loss | pass | 0.13239122347524 | 257 | Sphere log. N=995, baseline 0.5987454459, candidate 0.4663542224. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a four-or-more threshold]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=995, baseline 0.2047352991, candidate 0.1625211084. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=995, baseline 0.5987454459, candidate 0.4663542224. Score 0.13239122347524. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25882

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25880](#phase-25880) · [Earlier phase 22882](../../question_series/browse/probes_overlap.md#phase-22882) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.021951600203105 | 746 | Ordinary brier. N=3072, baseline 0.153436572, candidate 0.1314849718. |
| Ordinary midpoint, log loss | pass | 0.055602928138964 | 746 | Ordinary log. N=3072, baseline 0.4708206642, candidate 0.415217736. |
| Sphere midpoint, Brier loss | pass | 0.022578911547588 | 746 | Sphere brier. N=3072, baseline 0.1530462422, candidate 0.1304673307. |
| Sphere midpoint, log loss | pass | 0.063890864728613 | 746 | Sphere log. N=3072, baseline 0.4685407705, candidate 0.4046499058. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a four-or-more threshold]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3072, baseline 0.153436572, candidate 0.1314849718. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3072, baseline 0.4685407705, candidate 0.4046499058. Score 0.063890864728613. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25883

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22883](../../question_series/browse/probes_enrichment.md#phase-22883) · [Earlier phase 22883](../../question_series/browse/probes_enrichment.md#phase-22883) (four_pass) · Follow [25884](#phase-25884) / [25885](#phase-25885)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.010067512786854 | 362 | Cross-fitted calibration. N=4124, baseline 0.1233280467, candidate 0.1132605339. |
| Evaluation Brier loss | pass | 0.011183097464542 | 496 | Evaluation. N=4067, baseline 0.1211427484, candidate 0.109959651. |
| Evaluation squared angular loss | pass | 0.029139162764874 | 496 | Evaluation angular loss. N=4067, baseline 0.3237466557, candidate 0.294607493. |
| Weakest evaluation block, Brier loss | pass | 0.0083605406593964 | 496 | Four block gains 0.01241364, 0.01175257, 0.008360541, 0.01215756. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1233280467, candidate 0.1132605339. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a divisibility-by-three probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01241364, 0.01175257, 0.008360541, 0.01215756. Score 0.0083605406593964. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25884 and 25885. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25884

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25883](#phase-25883) · [Earlier phase 22884](../../question_series/browse/probes_compression.md#phase-22884) (four_fail) · Follow [25886](#phase-25886)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.34091481854839 | 496 | Clue absent 76/496, present 253/512; direction +1. |
| Evaluation rate difference | pass | 0.36789772727273 | 512 | Clue absent 78/528, present 264/512; direction +1. |
| Matched evaluation difference | pass | 0.37154510692382 | 1040 | Matched 1040/1040 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.36594460227273 | 512 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 76/496, present 253/512; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.36594460227273. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25886. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25885

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25883](#phase-25883) · [Earlier phase 22885](../../question_series/browse/probes_sphere.md#phase-22885) (four_fail) · Follow [25887](#phase-25887)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13313822971699 | 1527 | Clue absent 59/1589, present 260/1527; direction +1. |
| Evaluation rate difference | pass | 0.11960483733606 | 1482 | Clue absent 52/1482, present 239/1545; direction +1. |
| Matched evaluation difference | pass | 0.11770249825391 | 3027 | Matched 3027/3027 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.1189300735034 | 1482 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 59/1589, present 260/1527; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.1189300735034. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25887. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25886

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25884](#phase-25884) · [Earlier phase 22886](../../question_series/browse/probes_erasure.md#phase-22886) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0083359565648934 | 243 | Ordinary brier. N=1040, baseline 0.1966780208, candidate 0.1883420642. |
| Ordinary midpoint, log loss | pass | 0.018172579647427 | 243 | Ordinary log. N=1040, baseline 0.577915089, candidate 0.5597425093. |
| Sphere midpoint, Brier loss | pass | 0.0087036906651112 | 243 | Sphere brier. N=1040, baseline 0.196310108, candidate 0.1876064173. |
| Sphere midpoint, log loss | pass | 0.019333134536556 | 243 | Sphere log. N=1040, baseline 0.576802901, candidate 0.5574697665. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1040, baseline 0.1966780208, candidate 0.1883420642. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1040, baseline 0.576802901, candidate 0.5574697665. Score 0.019333134536556. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25887

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25885](#phase-25885) · [Earlier phase 22887](../../question_series/browse/probes_overlap.md#phase-22887) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00042465881197777 | 758 | Ordinary brier. N=3027, baseline 0.08408260958, candidate 0.08365795077. |
| Ordinary midpoint, log loss | pass | 0.0017885241677406 | 758 | Ordinary log. N=3027, baseline 0.3005124597, candidate 0.2987239356. |
| Sphere midpoint, Brier loss | pass | 0.00041093080802868 | 758 | Sphere brier. N=3027, baseline 0.08399747592, candidate 0.08358654511. |
| Sphere midpoint, log loss | pass | 0.0018332805776326 | 758 | Sphere log. N=3027, baseline 0.2997140135, candidate 0.2978807329. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3027, baseline 0.08408260958, candidate 0.08365795077. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3027, baseline 0.2997140135, candidate 0.2978807329. Score 0.0018332805776326. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25888

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22888](../../question_series/browse/probes_enrichment.md#phase-22888) · [Earlier phase 22888](../../question_series/browse/probes_enrichment.md#phase-22888) (four_pass) · Follow [25889](#phase-25889) / [25890](#phase-25890)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.030458429886358 | 368 | Cross-fitted calibration. N=4124, baseline 0.1880066724, candidate 0.1575482425. |
| Evaluation Brier loss | pass | 0.034831495298734 | 500 | Evaluation. N=4067, baseline 0.1905834131, candidate 0.1557519178. |
| Evaluation squared angular loss | pass | 0.085821270883904 | 500 | Evaluation angular loss. N=4067, baseline 0.4845259809, candidate 0.39870471. |
| Weakest evaluation block, Brier loss | pass | 0.029849531588552 | 500 | Four block gains 0.0387682, 0.03732363, 0.03366578, 0.02984953. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1880066724, candidate 0.1575482425. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an endpoint probe for zero or seven]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0387682, 0.03732363, 0.03366578, 0.02984953. Score 0.029849531588552. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25889 and 25890. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25889

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25888](#phase-25888) · [Earlier phase 22889](../../question_series/browse/probes_compression.md#phase-22889) (four_fail) · Follow [25891](#phase-25891)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.48662992125984 | 500 | Clue absent 112/500, present 361/508; direction +1. |
| Evaluation rate difference | pass | 0.49761820226049 | 516 | Clue absent 116/524, present 371/516; direction +1. |
| Matched evaluation difference | pass | 0.49659363470945 | 1040 | Matched 1040/1040 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.49568021776436 | 516 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 112/500, present 361/508; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.49568021776436. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25891. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25890

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25888](#phase-25888) · [Earlier phase 22890](../../question_series/browse/probes_sphere.md#phase-22890) (four_fail) · Follow [25892](#phase-25892)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.29243524828276 | 1519 | Clue absent 97/1519, present 569/1597; direction +1. |
| Evaluation rate difference | pass | 0.32183950725144 | 1475 | Clue absent 95/1552, present 565/1475; direction +1. |
| Matched evaluation difference | pass | 0.31744594901076 | 3027 | Matched 3027/3027 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.32116154114975 | 1475 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 97/1519, present 569/1597; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.32116154114975. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25892. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25891

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25889](#phase-25889) · [Earlier phase 22891](../../question_series/browse/probes_erasure.md#phase-22891) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.037203146556056 | 245 | Ordinary brier. N=1040, baseline 0.2033195798, candidate 0.1661164332. |
| Ordinary midpoint, log loss | pass | 0.084942963160539 | 245 | Ordinary log. N=1040, baseline 0.5978239429, candidate 0.5128809798. |
| Sphere midpoint, Brier loss | pass | 0.048377983253204 | 245 | Sphere brier. N=1040, baseline 0.2022969155, candidate 0.1539189323. |
| Sphere midpoint, log loss | pass | 0.11901025329822 | 245 | Sphere log. N=1040, baseline 0.5956111871, candidate 0.4766009338. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1040, baseline 0.2033195798, candidate 0.1661164332. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1040, baseline 0.5956111871, candidate 0.4766009338. Score 0.11901025329822. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25892

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25890](#phase-25890) · [Earlier phase 22892](../../question_series/browse/probes_overlap.md#phase-22892) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.023430519697756 | 758 | Ordinary brier. N=3027, baseline 0.1523948774, candidate 0.1289643577. |
| Ordinary midpoint, log loss | pass | 0.059328755304899 | 758 | Ordinary log. N=3027, baseline 0.4690896436, candidate 0.4097608883. |
| Sphere midpoint, Brier loss | pass | 0.024144188358938 | 758 | Sphere brier. N=3027, baseline 0.1519628509, candidate 0.1278186626. |
| Sphere midpoint, log loss | pass | 0.0679477337738 | 758 | Sphere log. N=3027, baseline 0.4667440539, candidate 0.3987963201. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3027, baseline 0.1523948774, candidate 0.1289643577. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3027, baseline 0.4667440539, candidate 0.3987963201. Score 0.0679477337738. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25893

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22893](../../question_series/browse/probes_enrichment.md#phase-22893) · [Earlier phase 22893](../../question_series/browse/probes_enrichment.md#phase-22893) (four_pass) · Follow [25894](#phase-25894) / [25895](#phase-25895)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0041188658721731 | 368 | Cross-fitted calibration. N=4124, baseline 0.10696549, candidate 0.1028466241. |
| Evaluation Brier loss | pass | 0.0036480368872601 | 503 | Evaluation. N=4067, baseline 0.1078844748, candidate 0.1042364379. |
| Evaluation squared angular loss | pass | 0.0088410738145203 | 503 | Evaluation angular loss. N=4067, baseline 0.2843010991, candidate 0.2754600253. |
| Weakest evaluation block, Brier loss | pass | 0.0021190139522571 | 503 | Four block gains 0.002542759, 0.002119014, 0.005357134, 0.004523285. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.10696549, candidate 0.1028466241. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a four-or-more threshold]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.002542759, 0.002119014, 0.005357134, 0.004523285. Score 0.0021190139522571. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25894 and 25895. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25894

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25893](#phase-25893) · [Earlier phase 22894](../../question_series/browse/probes_compression.md#phase-22894) (four_fail) · Follow [25896](#phase-25896)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25171174093956 | 503 | Clue absent 154/503, present 294/527; direction +1. |
| Evaluation rate difference | pass | 0.23414575746224 | 497 | Clue absent 160/521, present 269/497; direction +1. |
| Matched evaluation difference | pass | 0.23964846482835 | 1018 | Matched 1018/1018 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.23213368502763 | 497 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 154/503, present 294/527; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a four-or-more threshold], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.23213368502763. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25896. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25895

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25893](#phase-25893) · [Earlier phase 22895](../../question_series/browse/probes_sphere.md#phase-22895) (four_fail) · Follow [25897](#phase-25897)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.034488781472716 | 1542 | Clue absent 73/1542, present 127/1552; direction +1. |
| Evaluation rate difference | fail | 0.033192919348732 | 1520 | Clue absent 77/1529, present 127/1520; direction +1. |
| Matched evaluation difference | fail | 0.034189004711097 | 3049 | Matched 3049/3049 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.032535024611889 | 1520 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 73/1542, present 127/1552; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a four-or-more threshold], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.032535024611889. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25897. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25896

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25894](#phase-25894) · [Earlier phase 22896](../../question_series/browse/probes_erasure.md#phase-22896) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.004761131839604 | 243 | Ordinary brier. N=1018, baseline 0.233183599, candidate 0.2284224671. |
| Ordinary midpoint, log loss | pass | 0.0097272953883624 | 243 | Ordinary log. N=1018, baseline 0.6589280425, candidate 0.6492007472. |
| Sphere midpoint, Brier loss | pass | 0.0048651847589363 | 243 | Sphere brier. N=1018, baseline 0.2331099147, candidate 0.2282447299. |
| Sphere midpoint, log loss | pass | 0.0099513685127102 | 243 | Sphere log. N=1018, baseline 0.6587698512, candidate 0.6488184827. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1018, baseline 0.233183599, candidate 0.2284224671. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a central-band probe for counts two through five]. Third clue [a four-or-more threshold]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1018, baseline 0.6587698512, candidate 0.6488184827. Score 0.0099513685127102. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25897

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25895](#phase-25895) · [Earlier phase 22897](../../question_series/browse/probes_overlap.md#phase-22897) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00048627239625563 | 1509 | Ordinary brier. N=3049, baseline 0.06222330069, candidate 0.0617370283. |
| Ordinary midpoint, log loss | pass | 0.0040604204864135 | 1509 | Ordinary log. N=3049, baseline 0.2438647022, candidate 0.2398042817. |
| Sphere midpoint, Brier loss | pass | 0.00048918781492907 | 1509 | Sphere brier. N=3049, baseline 0.06222393974, candidate 0.06173475193. |
| Sphere midpoint, log loss | pass | 0.0041337866817456 | 1509 | Sphere log. N=3049, baseline 0.2438657108, candidate 0.2397319241. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3049, baseline 0.06222330069, candidate 0.0617370283. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an endpoint probe for zero or seven]. Third clue [a four-or-more threshold]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3049, baseline 0.2438657108, candidate 0.2397319241. Score 0.0041337866817456. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25898

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22898](../../question_series/browse/probes_enrichment.md#phase-22898) · [Earlier phase 22898](../../question_series/browse/probes_enrichment.md#phase-22898) (four_pass) · Follow [25899](#phase-25899) / [25900](#phase-25900)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.030612509795085 | 371 | Cross-fitted calibration. N=4124, baseline 0.152866177, candidate 0.1222536672. |
| Evaluation Brier loss | pass | 0.034701965340685 | 510 | Evaluation. N=4067, baseline 0.1550362199, candidate 0.1203342546. |
| Evaluation squared angular loss | pass | 0.099041559695334 | 510 | Evaluation angular loss. N=4067, baseline 0.4023450278, candidate 0.3033034681. |
| Weakest evaluation block, Brier loss | pass | 0.031678719600908 | 510 | Four block gains 0.03712661, 0.03608021, 0.03409322, 0.03167872. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a divisibility-by-three probe]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.152866177, candidate 0.1222536672. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an endpoint probe for zero or seven]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03712661, 0.03608021, 0.03409322, 0.03167872. Score 0.031678719600908. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25899 and 25900. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25899

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25898](#phase-25898) · [Earlier phase 22899](../../question_series/browse/probes_compression.md#phase-22899) (four_fail) · Follow [25901](#phase-25901)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.48250377073906 | 510 | Clue absent 209/510, present 464/520; direction +1. |
| Evaluation rate difference | pass | 0.50219257612254 | 504 | Clue absent 211/514, present 460/504; direction +1. |
| Matched evaluation difference | pass | 0.50249344685921 | 1018 | Matched 1018/1018 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.50020844913841 | 504 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 209/510, present 464/520; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.50020844913841. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25901. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25900

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25898](#phase-25898) · [Earlier phase 22900](../../question_series/browse/probes_sphere.md#phase-22900) (four_pass) · Follow [25902](#phase-25902)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.29400630914826 | 1509 | Clue absent 0/1509, present 466/1585; direction +1. |
| Evaluation rate difference | pass | 0.32010759919301 | 1487 | Clue absent 0/1562, present 476/1487; direction +1. |
| Matched evaluation difference | pass | 0.32004060629398 | 3049 | Matched 3049/3049 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.31943510423672 | 1487 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/1509, present 466/1585; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.31943510423672. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25902. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25901

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25899](#phase-25899) · [Earlier phase 22901](../../question_series/browse/probes_erasure.md#phase-22901) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0017984847863577 | 251 | Ordinary brier. N=1018, baseline 0.1787832168, candidate 0.176984732. |
| Ordinary midpoint, log loss | pass | 0.0047532382351625 | 251 | Ordinary log. N=1018, baseline 0.5373819643, candidate 0.5326287261. |
| Sphere midpoint, Brier loss | pass | 0.0023737083477403 | 251 | Sphere brier. N=1018, baseline 0.1772805878, candidate 0.1749068795. |
| Sphere midpoint, log loss | pass | 0.0069456826081519 | 251 | Sphere log. N=1018, baseline 0.5329175902, candidate 0.5259719076. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a divisibility-by-three probe]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1018, baseline 0.1787832168, candidate 0.176984732. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1018, baseline 0.5329175902, candidate 0.5259719076. Score 0.0069456826081519. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25902

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25900](#phase-25900) · [Earlier phase 22902](../../question_series/browse/probes_overlap.md#phase-22902) (four_fail)

**Conclusion** · Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 9.4878983510224e-05 | 750 | Ordinary brier. N=3049, baseline 0.1137180402, candidate 0.1136231612. |
| Ordinary midpoint, log loss | pass | 0.00021633318048281 | 750 | Ordinary log. N=3049, baseline 0.3583185402, candidate 0.358102207. |
| Sphere midpoint, Brier loss | pass | 2.9421181321168e-05 | 750 | Sphere brier. N=3049, baseline 0.1121520332, candidate 0.112122612. |
| Sphere midpoint, log loss | fail | -0.00053912032506509 | 750 | Sphere log. N=3049, baseline 0.3417238793, candidate 0.3422629997. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [a divisibility-by-three probe]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=3049, baseline 0.1137180402, candidate 0.1136231612. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a central-band probe for counts two through five]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=3049, baseline 0.3417238793, candidate 0.3422629997. Score -0.00053912032506509. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25903

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22903](../../question_series/browse/probes_enrichment.md#phase-22903) · [Earlier phase 22903](../../question_series/browse/probes_enrichment.md#phase-22903) (four_pass) · Follow [25904](#phase-25904) / [25905](#phase-25905)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0092345857758808 | 381 | Cross-fitted calibration. N=4124, baseline 0.121898023, candidate 0.1126634372. |
| Evaluation Brier loss | pass | 0.0089628052061779 | 520 | Evaluation. N=4067, baseline 0.1209795998, candidate 0.1120167946. |
| Evaluation squared angular loss | pass | 0.026462474131873 | 520 | Evaluation angular loss. N=4067, baseline 0.3201717822, candidate 0.2937093081. |
| Weakest evaluation block, Brier loss | pass | 0.006649207955753 | 520 | Four block gains 0.009790626, 0.009324452, 0.006649208, 0.01003235. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.121898023, candidate 0.1126634372. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a divisibility-by-three probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.009790626, 0.009324452, 0.006649208, 0.01003235. Score 0.006649207955753. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25904 and 25905. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25904

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25903](#phase-25903) · [Earlier phase 22904](../../question_series/browse/probes_compression.md#phase-22904) (four_fail) · Follow [25906](#phase-25906)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.28440170940171 | 520 | Clue absent 105/540, present 249/520; direction +1. |
| Evaluation rate difference | pass | 0.29015807424898 | 484 | Clue absent 91/484, present 241/504; direction +1. |
| Matched evaluation difference | pass | 0.29850606407438 | 988 | Matched 988/988 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.2880919585465 | 484 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 105/540, present 249/520; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.2880919585465. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25906. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25905

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25903](#phase-25903) · [Earlier phase 22905](../../question_series/browse/probes_sphere.md#phase-22905) (four_fail) · Follow [25907](#phase-25907)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15438107595058 | 1519 | Clue absent 30/1545, present 264/1519; direction +1. |
| Evaluation rate difference | pass | 0.14314871904798 | 1526 | Clue absent 39/1526, present 262/1553; direction +1. |
| Matched evaluation difference | pass | 0.14378972859155 | 3079 | Matched 3079/3079 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.14249341105323 | 1526 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 30/1545, present 264/1519; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.14249341105323. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25907. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25906

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25904](#phase-25904) · [Earlier phase 22906](../../question_series/browse/probes_erasure.md#phase-22906) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0083793070899539 | 252 | Ordinary brier. N=988, baseline 0.2075661904, candidate 0.1991868833. |
| Ordinary midpoint, log loss | pass | 0.018011634559142 | 252 | Ordinary log. N=988, baseline 0.6031564321, candidate 0.5851447975. |
| Sphere midpoint, Brier loss | pass | 0.0086020568279049 | 252 | Sphere brier. N=988, baseline 0.2074213102, candidate 0.1988192534. |
| Sphere midpoint, log loss | pass | 0.01863934738649 | 252 | Sphere log. N=988, baseline 0.6027442846, candidate 0.5841049372. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=988, baseline 0.2075661904, candidate 0.1991868833. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=988, baseline 0.6027442846, candidate 0.5841049372. Score 0.01863934738649. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25907

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25905](#phase-25905) · [Earlier phase 22907](../../question_series/browse/probes_overlap.md#phase-22907) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00045049535859495 | 749 | Ordinary brier. N=3079, baseline 0.08416970668, candidate 0.08371921132. |
| Ordinary midpoint, log loss | pass | 0.0018522168715122 | 749 | Ordinary log. N=3079, baseline 0.2960912835, candidate 0.2942390666. |
| Sphere midpoint, Brier loss | pass | 0.00042837861809077 | 749 | Sphere brier. N=3079, baseline 0.08406022069, candidate 0.08363184208. |
| Sphere midpoint, log loss | pass | 0.0020239651567569 | 749 | Sphere log. N=3079, baseline 0.294570044, candidate 0.2925460788. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3079, baseline 0.08416970668, candidate 0.08371921132. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3079, baseline 0.294570044, candidate 0.2925460788. Score 0.0020239651567569. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25908

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22908](../../question_series/browse/probes_enrichment.md#phase-22908) · [Earlier phase 22908](../../question_series/browse/probes_enrichment.md#phase-22908) (four_pass) · Follow [25909](#phase-25909) / [25910](#phase-25910)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.029875536769376 | 381 | Cross-fitted calibration. N=4124, baseline 0.1507143649, candidate 0.1208388281. |
| Evaluation Brier loss | pass | 0.029617862774764 | 520 | Evaluation. N=4067, baseline 0.1493386097, candidate 0.1197207469. |
| Evaluation squared angular loss | pass | 0.086593976324151 | 520 | Evaluation angular loss. N=4067, baseline 0.3904710689, candidate 0.3038770926. |
| Weakest evaluation block, Brier loss | pass | 0.026365866186067 | 520 | Four block gains 0.03559801, 0.02636587, 0.02812424, 0.02847202. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [an endpoint probe for zero or seven]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1507143649, candidate 0.1208388281. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a divisibility-by-three probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03559801, 0.02636587, 0.02812424, 0.02847202. Score 0.026365866186067. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25909 and 25910. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25909

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25908](#phase-25908) · [Earlier phase 22909](../../question_series/browse/probes_compression.md#phase-22909) (four_fail) · Follow [25911](#phase-25911)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.46638176638177 | 520 | Clue absent 230/540, present 464/520; direction +1. |
| Evaluation rate difference | pass | 0.454020726748 | 484 | Clue absent 222/484, present 460/504; direction +1. |
| Matched evaluation difference | pass | 0.45776447747558 | 988 | Matched 988/988 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.45195461104552 | 484 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 230/540, present 464/520; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.45195461104552. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25911. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25910

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25908](#phase-25908) · [Earlier phase 22910](../../question_series/browse/probes_sphere.md#phase-22910) (four_pass) · Follow [25912](#phase-25912)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.29295589203423 | 1519 | Clue absent 0/1545, present 445/1519; direction +1. |
| Evaluation rate difference | pass | 0.2994204764971 | 1526 | Clue absent 0/1526, present 465/1553; direction +1. |
| Matched evaluation difference | pass | 0.29971525656901 | 3079 | Matched 3079/3079 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.29876516850234 | 1526 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/1545, present 445/1519; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a divisibility-by-three probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.29876516850234. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25912. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25911

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25909](#phase-25909) · [Earlier phase 22911](../../question_series/browse/probes_erasure.md#phase-22911) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00094041049517141 | 251 | Ordinary brier. N=988, baseline 0.1754910521, candidate 0.1745506416. |
| Ordinary midpoint, log loss | pass | 0.0024787915490134 | 251 | Ordinary log. N=988, baseline 0.530315229, candidate 0.5278364375. |
| Sphere midpoint, Brier loss | pass | 0.0012166730029631 | 251 | Sphere brier. N=988, baseline 0.1739271772, candidate 0.1727105042. |
| Sphere midpoint, log loss | pass | 0.0035630266680911 | 251 | Sphere log. N=988, baseline 0.5256926049, candidate 0.5221295783. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=988, baseline 0.1754910521, candidate 0.1745506416. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a central-band probe for counts two through five]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=988, baseline 0.5256926049, candidate 0.5221295783. Score 0.0035630266680911. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25912

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25910](#phase-25910) · [Earlier phase 22912](../../question_series/browse/probes_overlap.md#phase-22912) (four_fail)

**Conclusion** · Supported — Ordinary midpoint, Brier loss. Failed — Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 1.0124962615585e-05 | 749 | Ordinary brier. N=3079, baseline 0.1116771669, candidate 0.111667042. |
| Ordinary midpoint, log loss | fail | -8.6255252707224e-05 | 749 | Ordinary log. N=3079, baseline 0.3541291544, candidate 0.3542154097. |
| Sphere midpoint, Brier loss | fail | -3.9443394373187e-05 | 749 | Sphere brier. N=3079, baseline 0.1102797086, candidate 0.110319152. |
| Sphere midpoint, log loss | fail | -0.00076240973824149 | 749 | Sphere log. N=3079, baseline 0.3386761443, candidate 0.339438554. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [an even-count probe] and [an endpoint probe for zero or seven]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss. Failed — Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=3079, baseline 0.1116771669, candidate 0.111667042. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a four-or-more threshold]. Third clue [a divisibility-by-three probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=3079, baseline 0.3386761443, candidate 0.339438554. Score -0.00076240973824149. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25913

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22913](../../question_series/browse/probes_enrichment.md#phase-22913) · [Earlier phase 22913](../../question_series/browse/probes_enrichment.md#phase-22913) (four_pass) · Follow [25914](#phase-25914) / [25915](#phase-25915)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.016908549633024 | 377 | Cross-fitted calibration. N=4124, baseline 0.1307079312, candidate 0.1137993816. |
| Evaluation Brier loss | pass | 0.016254575943108 | 518 | Evaluation. N=4067, baseline 0.1289170416, candidate 0.1126624656. |
| Evaluation squared angular loss | pass | 0.049424936154877 | 518 | Evaluation angular loss. N=4067, baseline 0.3440556959, candidate 0.2946307597. |
| Weakest evaluation block, Brier loss | pass | 0.014216843928608 | 518 | Four block gains 0.01740978, 0.01825263, 0.01421684, 0.01519846. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1307079312, candidate 0.1137993816. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an even-count probe]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01740978, 0.01825263, 0.01421684, 0.01519846. Score 0.014216843928608. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25914 and 25915. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25914

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25913](#phase-25913) · [Earlier phase 22914](../../question_series/browse/probes_compression.md#phase-22914) (mixed) · Follow [25916](#phase-25916)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.37661865161865 | 518 | Clue absent 23/520, present 218/518; direction +1. |
| Evaluation rate difference | pass | 0.39507654181567 | 504 | Clue absent 23/504, present 223/506; direction +1. |
| Matched evaluation difference | pass | 0.39868245566706 | 1010 | Matched 1010/1010 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.39309241483155 | 504 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 23/520, present 218/518; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.39309241483155. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25916. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25915

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25913](#phase-25913) · [Earlier phase 22915](../../question_series/browse/probes_sphere.md#phase-22915) (four_fail) · Follow [25917](#phase-25917)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.20763171590117 | 1533 | Clue absent 42/1533, present 365/1553; direction +1. |
| Evaluation rate difference | pass | 0.18803820869763 | 1519 | Clue absent 51/1538, present 336/1519; direction +1. |
| Matched evaluation difference | pass | 0.18876086150015 | 3057 | Matched 3057/3057 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.18737988085036 | 1519 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 42/1533, present 365/1553; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an even-count probe], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.18737988085036. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25917. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25916

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25914](#phase-25914) · [Earlier phase 22916](../../question_series/browse/probes_erasure.md#phase-22916) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.017291057177929 | 249 | Ordinary brier. N=1010, baseline 0.1560581221, candidate 0.1387670649. |
| Ordinary midpoint, log loss | pass | 0.039622329458387 | 249 | Ordinary log. N=1010, baseline 0.4739553203, candidate 0.4343329909. |
| Sphere midpoint, Brier loss | pass | 0.01795564812684 | 249 | Sphere brier. N=1010, baseline 0.1551483629, candidate 0.1371927148. |
| Sphere midpoint, log loss | pass | 0.046200914481185 | 249 | Sphere log. N=1010, baseline 0.4690701989, candidate 0.4228692844. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1010, baseline 0.1560581221, candidate 0.1387670649. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1010, baseline 0.4690701989, candidate 0.4228692844. Score 0.046200914481185. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25917

Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25915](#phase-25915) · [Earlier phase 22917](../../question_series/browse/probes_overlap.md#phase-22917) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0064158410923326 | 751 | Ordinary brier. N=3057, baseline 0.1035285647, candidate 0.09711272362. |
| Ordinary midpoint, log loss | pass | 0.022293857384415 | 751 | Ordinary log. N=3057, baseline 0.34744825, candidate 0.3251543926. |
| Sphere midpoint, Brier loss | pass | 0.0064005614810585 | 751 | Sphere brier. N=3057, baseline 0.1032601905, candidate 0.09685962898. |
| Sphere midpoint, log loss | pass | 0.02600204391712 | 751 | Sphere log. N=3057, baseline 0.3450982479, candidate 0.319096204. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · exact recovery of the count despite one marked erasure · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3057, baseline 0.1035285647, candidate 0.09711272362. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an even-count probe]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3057, baseline 0.3450982479, candidate 0.319096204. Score 0.02600204391712. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25918

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22918](../../question_series/browse/probes_enrichment.md#phase-22918) · [Earlier phase 22918](../../question_series/browse/probes_enrichment.md#phase-22918) (four_pass) · Follow [25919](#phase-25919) / [25920](#phase-25920)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.028457958696533 | 359 | Cross-fitted calibration. N=4124, baseline 0.1999192418, candidate 0.1714612832. |
| Evaluation Brier loss | pass | 0.033633562165121 | 497 | Evaluation. N=4067, baseline 0.2021787447, candidate 0.1685451826. |
| Evaluation squared angular loss | pass | 0.081408421649012 | 497 | Evaluation angular loss. N=4067, baseline 0.5110422649, candidate 0.4296338433. |
| Weakest evaluation block, Brier loss | pass | 0.028285978457078 | 497 | Four block gains 0.0376177, 0.03734846, 0.0315819, 0.02828598. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4124, baseline 0.1999192418, candidate 0.1714612832. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an endpoint probe for zero or seven]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0376177, 0.03734846, 0.0315819, 0.02828598. Score 0.028285978457078. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25919 and 25920. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25919

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25918](#phase-25918) · [Earlier phase 22919](../../question_series/browse/probes_compression.md#phase-22919) (mixed) · Follow [25921](#phase-25921)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.36035808194825 | 497 | Clue absent 57/497, present 257/541; direction +1. |
| Evaluation rate difference | pass | 0.39253401220236 | 483 | Clue absent 67/527, present 251/483; direction +1. |
| Matched evaluation difference | pass | 0.3843357067111 | 1010 | Matched 1010/1010 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.39046361882762 | 483 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 57/497, present 257/541; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.39046361882762. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25921. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25920

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25918](#phase-25918) · [Earlier phase 22920](../../question_series/browse/probes_sphere.md#phase-22920) (four_fail) · Follow [25922](#phase-25922)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.33043831141552 | 1522 | Clue absent 152/1522, present 673/1564; direction +1. |
| Evaluation rate difference | pass | 0.36128082976439 | 1508 | Clue absent 144/1549, present 685/1508; direction +1. |
| Matched evaluation difference | pass | 0.35964063140654 | 3057 | Matched 3057/3057 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.36061769979092 | 1508 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 152/1522, present 673/1564; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an endpoint probe for zero or seven], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.36061769979092. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25922. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25921

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25919](#phase-25919) · [Earlier phase 22921](../../question_series/browse/probes_erasure.md#phase-22921) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.027549856445581 | 243 | Ordinary brier. N=1010, baseline 0.1889545889, candidate 0.1614047325. |
| Ordinary midpoint, log loss | pass | 0.064301938820579 | 243 | Ordinary log. N=1010, baseline 0.558482371, candidate 0.4941804322. |
| Sphere midpoint, Brier loss | pass | 0.03110487360916 | 243 | Sphere brier. N=1010, baseline 0.1885062993, candidate 0.1574014257. |
| Sphere midpoint, log loss | pass | 0.080529285541611 | 243 | Sphere log. N=1010, baseline 0.5568909666, candidate 0.4763616811. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1010, baseline 0.1889545889, candidate 0.1614047325. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an even-count probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1010, baseline 0.5568909666, candidate 0.4763616811. Score 0.080529285541611. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25922

Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25920](#phase-25920) · [Earlier phase 22922](../../question_series/browse/probes_overlap.md#phase-22922) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.023901245924896 | 754 | Ordinary brier. N=3057, baseline 0.1746712803, candidate 0.1507700344. |
| Ordinary midpoint, log loss | pass | 0.057142993022486 | 754 | Ordinary log. N=3057, baseline 0.5245945765, candidate 0.4674515834. |
| Sphere midpoint, Brier loss | pass | 0.026121279552604 | 754 | Sphere brier. N=3057, baseline 0.1742121122, candidate 0.1480908326. |
| Sphere midpoint, log loss | pass | 0.070347300102894 | 754 | Sphere log. N=3057, baseline 0.5227560264, candidate 0.4524087263. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Finite questionnaires with known counts and bounded answer errors. |
| **What** | What specific proposition does this phase test? | Fault-tolerant follow-up questions · recognition of any replacement despite one incorrect reply · both [a four-or-more threshold] and [a central-band probe for counts two through five]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The fixed water-count questionnaires. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3057, baseline 0.1746712803, candidate 0.1507700344. |
| **When** | When were the measurements or evaluation partitions defined? | All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a divisibility-by-three probe]. Third clue [an endpoint probe for zero or seven]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3057, baseline 0.5227560264, candidate 0.4524087263. Score 0.070347300102894. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
