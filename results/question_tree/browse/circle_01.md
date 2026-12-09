# Conflicting circular answers · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25273

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a neighboring pair 30° apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22273](../../question_series/browse/circle_enrichment.md#phase-22273) · [Earlier phase 22273](../../question_series/browse/circle_enrichment.md#phase-22273) (incomplete) · Follow [25274](#phase-25274) / [25275](#phase-25275)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 3 | Cross-fitted calibration. Scored 162 cases, minimum required support 3. |
| Evaluation Brier loss | pass | 0.0043830209065771 | 6 | Evaluation. N=189, baseline 0.04881344347, candidate 0.04443042257. |
| Evaluation squared angular loss | pass | 0.019064085350807 | 6 | Evaluation angular loss. N=189, baseline 0.1273159257, candidate 0.1082518403. |
| Weakest evaluation block, Brier loss | fail | -0.016144906254815 | 6 | Four block gains 0.009561753, 0.02050062, 0.006143184, -0.01614491. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a neighboring pair 30° apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=189, baseline 0.04881344347, candidate 0.04443042257. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.009561753, 0.02050062, 0.006143184, -0.01614491. Score -0.016144906254815. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25274 and 25275. |

Ordinary decision code 66. Equivalent UAD sphere point (0.91803278688525, 0.39344262295082, -0.049180327868853).

## Phase 25274

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25273](#phase-25273) · [Earlier phase 22274](../../question_series/browse/circle_compression.md#phase-22274) (incomplete) · Follow [25276](#phase-25276)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference. Insufficient — Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.047619047619048 | 21 | Clue absent 1/21, present 0/128; direction -1. |
| Evaluation rate difference | pass | 0.25 | 16 | Clue absent 4/16, present 0/146; direction -1. |
| Matched evaluation difference | insufficient | — | 79 | Matched 79/162 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.1875 | 16 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 1/21, present 0/128; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.1875. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25276. |

Ordinary decision code 16. Equivalent UAD sphere point (0.14035087719298, 0.98245614035088, -0.12280701754386).

## Phase 25275

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25273](#phase-25273) · [Earlier phase 22275](../../question_series/browse/circle_sphere.md#phase-22275) (four_fail) · Follow [25277](#phase-25277)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.57142857142857 | 6 | Clue absent 4/7, present 0/6; direction -1. |
| Evaluation rate difference | pass | 0.38888888888889 | 9 | Clue absent 7/18, present 0/9; direction -1. |
| Matched evaluation difference | insufficient | — | 12 | Matched 12/27 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.27777777777778 | 9 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 4/7, present 0/6; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.27777777777778. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25277. |

Ordinary decision code 43. Equivalent UAD sphere point (0.49612403100775, 0.86821705426357, 0.0077519379844961).

## Phase 25276

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25274](#phase-25274) · [Earlier phase 22276](../../question_series/browse/circle_erasure.md#phase-22276) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0011938299892008 | 21 | Ordinary brier. N=162, baseline 0.02295524763, candidate 0.02414907762. |
| Ordinary midpoint, log loss | fail | -0.027723660659583 | 21 | Ordinary log. N=162, baseline 0.08927433965, candidate 0.1169980003. |
| Sphere midpoint, Brier loss | fail | -0.00094169831875 | 21 | Sphere brier. N=162, baseline 0.02321600832, candidate 0.02415770664. |
| Sphere midpoint, log loss | fail | -0.024525630602342 | 21 | Sphere log. N=162, baseline 0.09278781513, candidate 0.1173134457. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=162, baseline 0.02295524763, candidate 0.02414907762. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an equally spaced triple]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=162, baseline 0.09278781513, candidate 0.1173134457. Score -0.024525630602342. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25277

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25275](#phase-25275) · [Earlier phase 22277](../../question_series/browse/circle_overlap.md#phase-22277) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 27 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 27 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 27 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 27 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 27 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 27 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25278

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a neighboring pair 30° apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22278](../../question_series/browse/circle_enrichment.md#phase-22278) · [Earlier phase 22278](../../question_series/browse/circle_enrichment.md#phase-22278) (incomplete) · Follow [25279](#phase-25279) / [25280](#phase-25280)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 3 | Cross-fitted calibration. Scored 162 cases, minimum required support 3. |
| Evaluation Brier loss | pass | 0.012539654391586 | 6 | Evaluation. N=189, baseline 0.1449006623, candidate 0.1323610079. |
| Evaluation squared angular loss | pass | 0.036400331805286 | 6 | Evaluation angular loss. N=189, baseline 0.3962430757, candidate 0.3598427439. |
| Weakest evaluation block, Brier loss | fail | -0.0019043790819982 | 6 | Four block gains -0.001904379, 0.01716166, 0.003086055, 0.02953411. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a neighboring pair 30° apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=189, baseline 0.1449006623, candidate 0.1323610079. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001904379, 0.01716166, 0.003086055, 0.02953411. Score -0.0019043790819982. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25279 and 25280. |

Ordinary decision code 66. Equivalent UAD sphere point (0.91803278688525, 0.39344262295082, -0.049180327868853).

## Phase 25279

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25278](#phase-25278) · [Earlier phase 22279](../../question_series/browse/circle_compression.md#phase-22279) (incomplete) · Follow [25281](#phase-25281)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.38318452380952 | 21 | Clue absent 11/21, present 18/128; direction -1. |
| Evaluation rate difference | pass | 0.3972602739726 | 16 | Clue absent 8/16, present 15/146; direction -1. |
| Matched evaluation difference | insufficient | — | 79 | Matched 79/162 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.3347602739726 | 16 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 11/21, present 18/128; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.3347602739726. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25281. |

Ordinary decision code 43. Equivalent UAD sphere point (0.49612403100775, 0.86821705426357, 0.0077519379844961).

## Phase 25280

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25278](#phase-25278) · [Earlier phase 22280](../../question_series/browse/circle_sphere.md#phase-22280) (four_fail) · Follow [25282](#phase-25282)

**Conclusion** · Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.095238095238095 | 6 | Clue absent 3/7, present 2/6; direction -1. |
| Evaluation rate difference | fail | -0.22222222222222 | 9 | Clue absent 8/18, present 6/9; direction -1. |
| Matched evaluation difference | insufficient | — | 12 | Matched 12/27 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.33333333333333 | 9 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 3/7, present 2/6; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.33333333333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25282. |

Ordinary decision code 6. Equivalent UAD sphere point (0, 0.96, -0.28).

## Phase 25281

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25279](#phase-25279) · [Earlier phase 22281](../../question_series/browse/circle_erasure.md#phase-22281) (four_pass)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0081722831609057 | 12 | Ordinary brier. N=162, baseline 0.1137970402, candidate 0.105624757. |
| Ordinary midpoint, log loss | pass | 0.028999557130993 | 12 | Ordinary log. N=162, baseline 0.3872696425, candidate 0.3582700854. |
| Sphere midpoint, Brier loss | pass | 0.0091515695782042 | 12 | Sphere brier. N=162, baseline 0.113953256, candidate 0.1048016864. |
| Sphere midpoint, log loss | pass | 0.033330711150921 | 12 | Sphere log. N=162, baseline 0.3874730947, candidate 0.3541423835. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=162, baseline 0.1137970402, candidate 0.105624757. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an equally spaced triple]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=162, baseline 0.3874730947, candidate 0.3541423835. Score 0.033330711150921. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25282

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25280](#phase-25280) · [Earlier phase 22282](../../question_series/browse/circle_overlap.md#phase-22282) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.004396376606198 | 6 | Ordinary brier. N=27, baseline 0.2676106033, candidate 0.2632142267. |
| Ordinary midpoint, log loss | pass | 0.0073746417836973 | 6 | Ordinary log. N=27, baseline 0.7293276356, candidate 0.7219529938. |
| Sphere midpoint, Brier loss | pass | 0.0037930675275357 | 6 | Sphere brier. N=27, baseline 0.2676305649, candidate 0.2638374974. |
| Sphere midpoint, log loss | pass | 0.0059494356232375 | 6 | Sphere log. N=27, baseline 0.72936997, candidate 0.7234205344. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=27, baseline 0.2676106033, candidate 0.2632142267. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=27, baseline 0.72936997, candidate 0.7234205344. Score 0.0059494356232375. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25283

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22283](../../question_series/browse/circle_enrichment.md#phase-22283) · [Earlier phase 22283](../../question_series/browse/circle_enrichment.md#phase-22283) (incomplete) · Follow [25284](#phase-25284) / [25285](#phase-25285)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss. Failed — Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0023004288998583 | 6 | Cross-fitted calibration. N=162, baseline 0.02566726069, candidate 0.02336683179. |
| Evaluation Brier loss | pass | 0.0019639222278839 | 19 | Evaluation. N=189, baseline 0.04380734623, candidate 0.04184342401. |
| Evaluation squared angular loss | fail | -0.0055883138225941 | 19 | Evaluation angular loss. N=189, baseline 0.1060664226, candidate 0.1116547364. |
| Weakest evaluation block, Brier loss | fail | -0.004680554522454 | 19 | Four block gains 0.002056181, 0.007687596, 0.003398011, -0.004680555. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss. Failed — Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=162, baseline 0.02566726069, candidate 0.02336683179. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an equally spaced triple]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.002056181, 0.007687596, 0.003398011, -0.004680555. Score -0.004680554522454. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25284 and 25285. |

Ordinary decision code 36. Equivalent UAD sphere point (0.8, 0, -0.6).

## Phase 25284

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25283](#phase-25283) · [Earlier phase 22284](../../question_series/browse/circle_compression.md#phase-22284) (incomplete) · Follow [25286](#phase-25286)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 56 | Clue absent 0/77, present 0/56; direction +1. |
| Evaluation rate difference | fail | 0 | 70 | Clue absent 0/70, present 0/80; direction +1. |
| Matched evaluation difference | fail | 0 | 141 | Matched 141/150 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.014285714285714 | 70 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/77, present 0/56; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.014285714285714. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25286. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25285

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25283](#phase-25283) · [Earlier phase 22285](../../question_series/browse/circle_sphere.md#phase-22285) (mixed) · Follow [25287](#phase-25287)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.26315789473684 | 10 | Clue absent 5/19, present 0/10; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 11/39, present 0/0; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/39 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 5/19, present 0/10; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25287. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 25286

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25284](#phase-25284) · [Earlier phase 22286](../../question_series/browse/circle_erasure.md#phase-22286) (four_pass)

**Conclusion** · Supported — Ordinary midpoint, log loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss, Sphere midpoint, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -2.8052666845325e-05 | 8 | Ordinary brier. N=150, baseline 3.28436503e-05, candidate 6.089631714e-05. |
| Ordinary midpoint, log loss | pass | 0.00046066539909853 | 8 | Ordinary log. N=150, baseline 0.00571706525, candidate 0.005256399851. |
| Sphere midpoint, Brier loss | fail | -9.5914678500921e-06 | 8 | Sphere brier. N=150, baseline 3.070217092e-05, candidate 4.029363877e-05. |
| Sphere midpoint, log loss | pass | 0.00068591121792564 | 8 | Sphere log. N=150, baseline 0.005533551419, candidate 0.004847640201. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, log loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss, Sphere midpoint, Brier loss. Ordinary midpoint, Brier loss. Ordinary brier. N=150, baseline 3.28436503e-05, candidate 6.089631714e-05. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=150, baseline 0.005533551419, candidate 0.004847640201. Score 0.00068591121792564. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 10. Equivalent UAD sphere point (0.24242424242424, 0.24242424242424, -0.93939393939394).

## Phase 25287

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25285](#phase-25285) · [Earlier phase 22287](../../question_series/browse/circle_overlap.md#phase-22287) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 39 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 39 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 39 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 39 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 39 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a neighboring pair 30° apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 39 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25288

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22288](../../question_series/browse/circle_enrichment.md#phase-22288) · [Earlier phase 22288](../../question_series/browse/circle_enrichment.md#phase-22288) (incomplete) · Follow [25289](#phase-25289) / [25290](#phase-25290)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0019187416780794 | 6 | Cross-fitted calibration. N=162, baseline 0.1502029153, candidate 0.1482841737. |
| Evaluation Brier loss | pass | 0.0083724788886317 | 19 | Evaluation. N=189, baseline 0.1282044007, candidate 0.1198319218. |
| Evaluation squared angular loss | pass | 0.027312843133876 | 19 | Evaluation angular loss. N=189, baseline 0.3532930979, candidate 0.3259802548. |
| Weakest evaluation block, Brier loss | fail | -0.0013876195430595 | 19 | Four block gains 0.01870152, 0.001462328, -0.00138762, 0.01566762. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=162, baseline 0.1502029153, candidate 0.1482841737. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an equally spaced triple]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.01870152, 0.001462328, -0.00138762, 0.01566762. Score -0.0013876195430595. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25289 and 25290. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25289

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25288](#phase-25288) · [Earlier phase 22289](../../question_series/browse/circle_compression.md#phase-22289) (incomplete) · Follow [25291](#phase-25291)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12337662337662 | 56 | Clue absent 15/77, present 4/56; direction -1. |
| Evaluation rate difference | pass | 0.22857142857143 | 70 | Clue absent 16/70, present 0/80; direction -1. |
| Matched evaluation difference | pass | 0.19047619047619 | 141 | Matched 141/150 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21428571428571 | 70 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 15/77, present 4/56; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21428571428571. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25291. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25290

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25288](#phase-25288) · [Earlier phase 22290](../../question_series/browse/circle_sphere.md#phase-22290) (four_fail) · Follow [25292](#phase-25292)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.17894736842105 | 10 | Clue absent 11/19, present 4/10; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 21/39, present 0/0; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/39 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 11/19, present 4/10; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25292. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 25291

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25289](#phase-25289) · [Earlier phase 22291](../../question_series/browse/circle_erasure.md#phase-22291) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 150 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 150 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 150 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 150 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 150 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 150 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25292

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25290](#phase-25290) · [Earlier phase 22292](../../question_series/browse/circle_overlap.md#phase-22292) (four_pass)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 39 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 39 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 39 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 39 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 39 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a neighboring pair 30° apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 39 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25293

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22293](../../question_series/browse/circle_enrichment.md#phase-22293) · [Earlier phase 22293](../../question_series/browse/circle_enrichment.md#phase-22293) (four_fail) · Follow [25294](#phase-25294) / [25295](#phase-25295)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0061967121372293 | 6 | Cross-fitted calibration. N=162, baseline 0.0294531644, candidate 0.02325645226. |
| Evaluation Brier loss | pass | 0.013665650347519 | 19 | Evaluation. N=189, baseline 0.05350908985, candidate 0.03984343951. |
| Evaluation squared angular loss | pass | 0.032348610539198 | 19 | Evaluation angular loss. N=189, baseline 0.1360795523, candidate 0.1037309418. |
| Weakest evaluation block, Brier loss | fail | -0.0044773342575071 | 19 | Four block gains 0.02043931, 0.0269417, 0.01426766, -0.004477334. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=162, baseline 0.0294531644, candidate 0.02325645226. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.02043931, 0.0269417, 0.01426766, -0.004477334. Score -0.0044773342575071. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25294 and 25295. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25294

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25293](#phase-25293) · [Earlier phase 22294](../../question_series/browse/circle_compression.md#phase-22294) (incomplete) · Follow [25296](#phase-25296)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 9 | Clue absent 0/9, present 0/56; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 0/80; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/80 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 0/9, present 0/56; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25296. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 25295

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25293](#phase-25293) · [Earlier phase 22295](../../question_series/browse/circle_sphere.md#phase-22295) (mixed) · Follow [25297](#phase-25297)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.26315789473684 | 19 | Clue absent 5/19, present 0/78; direction -1. |
| Evaluation rate difference | pass | 0.32352941176471 | 34 | Clue absent 11/34, present 0/75; direction -1. |
| Matched evaluation difference | pass | 0.39583333333333 | 98 | Matched 98/109 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.29411764705882 | 34 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 5/19, present 0/78; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.29411764705882. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25297. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25296

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25294](#phase-25294) · [Earlier phase 22296](../../question_series/browse/circle_erasure.md#phase-22296) (four_pass)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 80 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 80 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 80 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 80 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 80 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a neighboring pair 30° apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 80 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25297

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25295](#phase-25295) · [Earlier phase 22297](../../question_series/browse/circle_overlap.md#phase-22297) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 109 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 109 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 109 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 109 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 109 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 109 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25298

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22298](../../question_series/browse/circle_enrichment.md#phase-22298) · [Earlier phase 22298](../../question_series/browse/circle_enrichment.md#phase-22298) (four_fail) · Follow [25299](#phase-25299) / [25300](#phase-25300)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.011854326887501 | 6 | Cross-fitted calibration. N=162, baseline 0.1616983314, candidate 0.1498440045. |
| Evaluation Brier loss | pass | 0.0053510036582166 | 19 | Evaluation. N=189, baseline 0.1367765292, candidate 0.1314255255. |
| Evaluation squared angular loss | pass | 0.02402660234994 | 19 | Evaluation angular loss. N=189, baseline 0.3694735972, candidate 0.3454469949. |
| Weakest evaluation block, Brier loss | fail | -0.017013782035049 | 19 | Four block gains -0.01701378, 0.001234744, 0.002265351, 0.03050692. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=162, baseline 0.1616983314, candidate 0.1498440045. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.01701378, 0.001234744, 0.002265351, 0.03050692. Score -0.017013782035049. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25299 and 25300. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25299

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25298](#phase-25298) · [Earlier phase 22299](../../question_series/browse/circle_compression.md#phase-22299) (incomplete) · Follow [25301](#phase-25301)

**Conclusion** · Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.26190476190476 | 9 | Clue absent 3/9, present 4/56; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 0/0, present 0/80; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/80 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 3/9, present 4/56; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25301. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 25300

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25298](#phase-25298) · [Earlier phase 22300](../../question_series/browse/circle_sphere.md#phase-22300) (mixed) · Follow [25302](#phase-25302)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Failed — Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.37381916329285 | 19 | Clue absent 11/19, present 16/78; direction -1. |
| Evaluation rate difference | pass | 0.19058823529412 | 34 | Clue absent 16/34, present 21/75; direction -1. |
| Matched evaluation difference | fail | 0.080357142857143 | 98 | Matched 98/109 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.16117647058824 | 34 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Failed — Matched evaluation difference. Calibration rate difference. Clue absent 11/19, present 16/78; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.16117647058824. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25302. |

Ordinary decision code 37. Equivalent UAD sphere point (0.79012345679012, 0.19753086419753, -0.58024691358025).

## Phase 25301

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25299](#phase-25299) · [Earlier phase 22301](../../question_series/browse/circle_erasure.md#phase-22301) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 80 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 80 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 80 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 80 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 80 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a neighboring pair 30° apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 80 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25302

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25300](#phase-25300) · [Earlier phase 22302](../../question_series/browse/circle_overlap.md#phase-22302) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 109 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 109 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 109 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 109 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 109 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 109 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25303

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22303](../../question_series/browse/circle_enrichment.md#phase-22303) · [Earlier phase 22303](../../question_series/browse/circle_enrichment.md#phase-22303) (four_fail) · Follow [25304](#phase-25304) / [25305](#phase-25305)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 4 | Cross-fitted calibration. Scored 162 cases, minimum required support 4. |
| Evaluation Brier loss | pass | 0.011778146274137 | 7 | Evaluation. N=189, baseline 0.04789024549, candidate 0.03611209921. |
| Evaluation squared angular loss | pass | 0.031932619902269 | 7 | Evaluation angular loss. N=189, baseline 0.1230039177, candidate 0.09107129783. |
| Weakest evaluation block, Brier loss | pass | 0.00060452055056621 | 7 | Four block gains 0.01383729, 0.0255745, 0.008752913, 0.0006045206. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=189, baseline 0.04789024549, candidate 0.03611209921. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01383729, 0.0255745, 0.008752913, 0.0006045206. Score 0.00060452055056621. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25304 and 25305. |

Ordinary decision code 67. Equivalent UAD sphere point (0.86821705426357, 0.49612403100775, 0.0077519379844961).

## Phase 25304

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25303](#phase-25303) · [Earlier phase 22304](../../question_series/browse/circle_compression.md#phase-22304) (incomplete) · Follow [25306](#phase-25306)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference. Insufficient — Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.047619047619048 | 21 | Clue absent 1/21, present 0/125; direction -1. |
| Evaluation rate difference | pass | 0.19047619047619 | 21 | Clue absent 4/21, present 0/142; direction -1. |
| Matched evaluation difference | insufficient | — | 79 | Matched 79/163 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.14285714285714 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 1/21, present 0/125; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.14285714285714. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25306. |

Ordinary decision code 16. Equivalent UAD sphere point (0.14035087719298, 0.98245614035088, -0.12280701754386).

## Phase 25305

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25303](#phase-25303) · [Earlier phase 22305](../../question_series/browse/circle_sphere.md#phase-22305) (mixed) · Follow [25307](#phase-25307)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.57142857142857 | 7 | Clue absent 4/7, present 0/9; direction -1. |
| Evaluation rate difference | pass | 0.53846153846154 | 13 | Clue absent 7/13, present 0/13; direction -1. |
| Matched evaluation difference | pass | 0.61111111111111 | 24 | Matched 24/26 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.46153846153846 | 13 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 4/7, present 0/9; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.46153846153846. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25307. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25306

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25304](#phase-25304) · [Earlier phase 22306](../../question_series/browse/circle_erasure.md#phase-22306) (four_pass)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.001130588376574 | 21 | Ordinary brier. N=163, baseline 0.02285794227, candidate 0.02398853065. |
| Ordinary midpoint, log loss | fail | -0.026033314080206 | 21 | Ordinary log. N=163, baseline 0.08985607317, candidate 0.1158893873. |
| Sphere midpoint, Brier loss | fail | -0.00089781968494275 | 21 | Sphere brier. N=163, baseline 0.02309982662, candidate 0.0239976463. |
| Sphere midpoint, log loss | fail | -0.023122516459094 | 21 | Sphere log. N=163, baseline 0.0930894444, candidate 0.1162119609. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=163, baseline 0.02285794227, candidate 0.02398853065. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an equally spaced triple]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=163, baseline 0.0930894444, candidate 0.1162119609. Score -0.023122516459094. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25307

Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25305](#phase-25305) · [Earlier phase 22307](../../question_series/browse/circle_overlap.md#phase-22307) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 26 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 26 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 26 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 26 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 26 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an equally spaced triple]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 26 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25308

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22308](../../question_series/browse/circle_enrichment.md#phase-22308) · [Earlier phase 22308](../../question_series/browse/circle_enrichment.md#phase-22308) (four_fail) · Follow [25309](#phase-25309) / [25310](#phase-25310)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 4 | Cross-fitted calibration. Scored 162 cases, minimum required support 4. |
| Evaluation Brier loss | pass | 0.012583751494308 | 7 | Evaluation. N=189, baseline 0.1468257573, candidate 0.1342420058. |
| Evaluation squared angular loss | pass | 0.035366012937535 | 7 | Evaluation angular loss. N=189, baseline 0.3987547867, candidate 0.3633887738. |
| Weakest evaluation block, Brier loss | fail | -0.01027439959431 | 7 | Four block gains -0.0102744, 0.0142704, 0.005106883, 0.03721708. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=189, baseline 0.1468257573, candidate 0.1342420058. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0102744, 0.0142704, 0.005106883, 0.03721708. Score -0.01027439959431. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25309 and 25310. |

Ordinary decision code 66. Equivalent UAD sphere point (0.91803278688525, 0.39344262295082, -0.049180327868853).

## Phase 25309

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25308](#phase-25308) · [Earlier phase 22309](../../question_series/browse/circle_compression.md#phase-22309) (incomplete) · Follow [25311](#phase-25311)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.37980952380952 | 21 | Clue absent 11/21, present 18/125; direction -1. |
| Evaluation rate difference | pass | 0.39168343393696 | 21 | Clue absent 10/21, present 12/142; direction -1. |
| Matched evaluation difference | insufficient | — | 79 | Matched 79/163 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.34406438631791 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 11/21, present 18/125; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.34406438631791. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25311. |

Ordinary decision code 43. Equivalent UAD sphere point (0.49612403100775, 0.86821705426357, 0.0077519379844961).

## Phase 25310

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25308](#phase-25308) · [Earlier phase 22310](../../question_series/browse/circle_sphere.md#phase-22310) (mixed) · Follow [25312](#phase-25312)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.20634920634921 | 7 | Clue absent 3/7, present 2/9; direction -1. |
| Evaluation rate difference | fail | -0.23076923076923 | 13 | Clue absent 6/13, present 9/13; direction -1. |
| Matched evaluation difference | fail | -0.45238095238095 | 24 | Matched 24/26 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.30769230769231 | 13 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 3/7, present 2/9; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.30769230769231. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25312. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 25311

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25309](#phase-25309) · [Earlier phase 22311](../../question_series/browse/circle_erasure.md#phase-22311) (four_pass)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.007425100110176 | 12 | Ordinary brier. N=163, baseline 0.1081611366, candidate 0.1007360365. |
| Ordinary midpoint, log loss | pass | 0.026385919643385 | 12 | Ordinary log. N=163, baseline 0.3737497364, candidate 0.3473638167. |
| Sphere midpoint, Brier loss | pass | 0.0084611722871673 | 12 | Sphere brier. N=163, baseline 0.1082954764, candidate 0.09983430415. |
| Sphere midpoint, log loss | pass | 0.030873338570928 | 12 | Sphere log. N=163, baseline 0.3738736429, candidate 0.3430003043. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=163, baseline 0.1081611366, candidate 0.1007360365. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an equally spaced triple]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=163, baseline 0.3738736429, candidate 0.3430003043. Score 0.030873338570928. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25312

Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25310](#phase-25310) · [Earlier phase 22312](../../question_series/browse/circle_overlap.md#phase-22312) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 26 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 26 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 26 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 26 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 26 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an equally spaced triple]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 26 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25313

Conflicting circular answers · a single direction acceptable to every record · both [a neighboring pair 30° apart] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22313](../../question_series/browse/circle_enrichment.md#phase-22313) · [Earlier phase 22313](../../question_series/browse/circle_enrichment.md#phase-22313) (incomplete) · Follow [25314](#phase-25314) / [25315](#phase-25315)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Insufficient — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0061789881175866 | 5 | Cross-fitted calibration. N=162, baseline 0.02641063697, candidate 0.02023164885. |
| Evaluation Brier loss | insufficient | — | 0 | Evaluation. Scored 189 cases, minimum required support 0. |
| Evaluation squared angular loss | insufficient | — | 0 | Evaluation angular loss. Scored 189 cases, minimum required support 0. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains unscored, 0.0095742, 0.007933485, 0.004005158. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [a neighboring pair 30° apart] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Insufficient — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=162, baseline 0.02641063697, candidate 0.02023164885. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [four or more marked directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, 0.0095742, 0.007933485, 0.004005158. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25314 and 25315. |

Ordinary decision code 53. Equivalent UAD sphere point (0.52287581699346, 0.83660130718954, 0.16339869281046).

## Phase 25314

Conflicting circular answers · a single direction acceptable to every record · both [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25313](#phase-25313) · [Earlier phase 22314](../../question_series/browse/circle_compression.md#phase-22314) (incomplete) · Follow [25316](#phase-25316)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Evaluation rate difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Matched evaluation difference | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |
| Worst single label flip | insufficient | — | 0 | A calibration clue level is absent; the direction is unknown. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25316. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25315

Conflicting circular answers · a single direction acceptable to every record · both [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25313](#phase-25313) · [Earlier phase 22315](../../question_series/browse/circle_sphere.md#phase-22315) (mixed) · Follow [25317](#phase-25317)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.46153846153846 | 8 | Clue absent 4/8, present 1/26; direction -1. |
| Evaluation rate difference | pass | 0.2775 | 16 | Clue absent 7/16, present 4/25; direction -1. |
| Matched evaluation difference | pass | 0.24675324675325 | 29 | Matched 29/41 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.215 | 16 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 4/8, present 1/26; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.215. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25317. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25316

Conflicting circular answers · a single direction acceptable to every record · both [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25314](#phase-25314) · [Earlier phase 22316](../../question_series/browse/circle_erasure.md#phase-22316) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 148 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 148 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 148 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 148 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 148 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an equally spaced triple]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 148 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25317

Conflicting circular answers · a single direction acceptable to every record · both [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25315](#phase-25315) · [Earlier phase 22317](../../question_series/browse/circle_overlap.md#phase-22317) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 41 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 41 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 41 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 41 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · both [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 41 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 41 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25318

Conflicting circular answers · a conflict repairable by deleting one direction · both [a neighboring pair 30° apart] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22318](../../question_series/browse/circle_enrichment.md#phase-22318) · [Earlier phase 22318](../../question_series/browse/circle_enrichment.md#phase-22318) (incomplete) · Follow [25319](#phase-25319) / [25320](#phase-25320)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.002242983263469 | 7 | Cross-fitted calibration. N=162, baseline 0.1527357119, candidate 0.1504927286. |
| Evaluation Brier loss | pass | 0.010374088772722 | 11 | Evaluation. N=189, baseline 0.1345121509, candidate 0.1241380621. |
| Evaluation squared angular loss | pass | 0.033008197760467 | 11 | Evaluation angular loss. N=189, baseline 0.3640617048, candidate 0.331053507. |
| Weakest evaluation block, Brier loss | pass | 0.0022295343887106 | 11 | Four block gains 0.02424393, 0.003579078, 0.002229534, 0.01306555. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [a neighboring pair 30° apart] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=162, baseline 0.1527357119, candidate 0.1504927286. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an equally spaced triple]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02424393, 0.003579078, 0.002229534, 0.01306555. Score 0.0022295343887106. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25319 and 25320. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25319

Conflicting circular answers · a conflict repairable by deleting one direction · both [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25318](#phase-25318) · [Earlier phase 22319](../../question_series/browse/circle_compression.md#phase-22319) (incomplete) · Follow [25321](#phase-25321)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15093399750934 | 55 | Clue absent 15/73, present 3/55; direction -1. |
| Evaluation rate difference | pass | 0.24285714285714 | 70 | Clue absent 17/70, present 0/78; direction -1. |
| Matched evaluation difference | pass | 0.19047619047619 | 141 | Matched 141/148 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.22857142857143 | 70 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 15/73, present 3/55; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.22857142857143. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25321. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25320

Conflicting circular answers · a conflict repairable by deleting one direction · both [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25318](#phase-25318) · [Earlier phase 22320](../../question_series/browse/circle_sphere.md#phase-22320) (four_fail) · Follow [25322](#phase-25322)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.023715415019763 | 11 | Clue absent 11/23, present 5/11; direction -1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 20/39, present 0/2; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/41 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 11/23, present 5/11; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25322. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 25321

Conflicting circular answers · a conflict repairable by deleting one direction · both [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25319](#phase-25319) · [Earlier phase 22321](../../question_series/browse/circle_erasure.md#phase-22321) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0036625201855004 | 6 | Ordinary brier. N=148, baseline 0.09464220365, candidate 0.09830472383. |
| Ordinary midpoint, log loss | fail | -0.015425573960501 | 6 | Ordinary log. N=148, baseline 0.326042559, candidate 0.341468133. |
| Sphere midpoint, Brier loss | fail | -0.0037516237853246 | 6 | Sphere brier. N=148, baseline 0.09432739719, candidate 0.09807902098. |
| Sphere midpoint, log loss | fail | -0.016019520790266 | 6 | Sphere log. N=148, baseline 0.3241510677, candidate 0.3401705885. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=148, baseline 0.09464220365, candidate 0.09830472383. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=148, baseline 0.3241510677, candidate 0.3401705885. Score -0.016019520790266. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25322

Conflicting circular answers · a conflict repairable by deleting one direction · both [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25320](#phase-25320) · [Earlier phase 22322](../../question_series/browse/circle_overlap.md#phase-22322) (four_pass)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00049761218442759 | 8 | Ordinary brier. N=41, baseline 0.2495299775, candidate 0.2490323653. |
| Ordinary midpoint, log loss | pass | 0.00099590079595235 | 8 | Ordinary log. N=41, baseline 0.6922041832, candidate 0.6912082824. |
| Sphere midpoint, Brier loss | pass | 0.00049721703927411 | 8 | Sphere brier. N=41, baseline 0.2495298932, candidate 0.2490326761. |
| Sphere midpoint, log loss | pass | 0.00099510916994328 | 8 | Sphere log. N=41, baseline 0.6922040134, candidate 0.6912089043. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · both [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=41, baseline 0.2495299775, candidate 0.2490323653. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [four or more marked directions]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=41, baseline 0.6922040134, candidate 0.6912089043. Score 0.00099510916994328. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
