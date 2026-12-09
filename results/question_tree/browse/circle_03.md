# Conflicting circular answers · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25373

Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22373](../../question_series/browse/circle_enrichment.md#phase-22373) · [Earlier phase 22373](../../question_series/browse/circle_enrichment.md#phase-22373) (incomplete) · Follow [25374](#phase-25374) / [25375](#phase-25375)

**Conclusion** · Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 162 cases, minimum required support 0. |
| Evaluation Brier loss | fail | -0.00049537386152902 | 6 | Evaluation. N=189, baseline 0.03797688022, candidate 0.03847225409. |
| Evaluation squared angular loss | fail | -0.0011115170055851 | 6 | Evaluation angular loss. N=189, baseline 0.09685087877, candidate 0.09796239578. |
| Weakest evaluation block, Brier loss | fail | -0.0026225883000083 | 6 | Four block gains -0.001314887, 0.00327663, -0.001107468, -0.002622588. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=189, baseline 0.03797688022, candidate 0.03847225409. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an equally spaced triple]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001314887, 0.00327663, -0.001107468, -0.002622588. Score -0.0026225883000083. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25374 and 25375. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 25374

Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25373](#phase-25373) · [Earlier phase 22374](../../question_series/browse/circle_compression.md#phase-22374) (incomplete) · Follow [25376](#phase-25376)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.011111111111111 | 65 | Clue absent 1/90, present 0/65; direction -1. |
| Evaluation rate difference | fail | 0.041666666666667 | 80 | Clue absent 4/96, present 0/80; direction -1. |
| Matched evaluation difference | fail | 0.050632911392405 | 157 | Matched 157/176 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.029166666666667 | 80 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 1/90, present 0/65; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.029166666666667. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25376. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25375

Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25373](#phase-25373) · [Earlier phase 22375](../../question_series/browse/circle_sphere.md#phase-22375) (four_fail) · Follow [25377](#phase-25377)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 1 | Clue absent 4/6, present 0/1; direction -1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 7/13, present 0/0; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/13 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 4/6, present 0/1; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25377. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25376

Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25374](#phase-25374) · [Earlier phase 22376](../../question_series/browse/circle_erasure.md#phase-22376) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00016833302196708 | 9 | Ordinary brier. N=176, baseline 0.0222605839, candidate 0.02242891692. |
| Ordinary midpoint, log loss | fail | -0.006582058577113 | 9 | Ordinary log. N=176, baseline 0.1094040148, candidate 0.1159860734. |
| Sphere midpoint, Brier loss | fail | -0.0001469244499912 | 9 | Sphere brier. N=176, baseline 0.02226746365, candidate 0.0224143881. |
| Sphere midpoint, log loss | fail | -0.0060512120138478 | 9 | Sphere log. N=176, baseline 0.1096688208, candidate 0.1157200328. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=176, baseline 0.0222605839, candidate 0.02242891692. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=176, baseline 0.1096688208, candidate 0.1157200328. Score -0.0060512120138478. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25377

Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25375](#phase-25375) · [Earlier phase 22377](../../question_series/browse/circle_overlap.md#phase-22377) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 13 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 13 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 13 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 13 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 13 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 13 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25378

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22378](../../question_series/browse/circle_enrichment.md#phase-22378) · [Earlier phase 22378](../../question_series/browse/circle_enrichment.md#phase-22378) (incomplete) · Follow [25379](#phase-25379) / [25380](#phase-25380)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 162 cases, minimum required support 0. |
| Evaluation Brier loss | pass | 0.017054534198662 | 6 | Evaluation. N=189, baseline 0.1528840528, candidate 0.1358295186. |
| Evaluation squared angular loss | pass | 0.041521686114831 | 6 | Evaluation angular loss. N=189, baseline 0.4089960542, candidate 0.3674743681. |
| Weakest evaluation block, Brier loss | pass | 0.0034837187662487 | 6 | Four block gains 0.03052359, 0.01364847, 0.003483719, 0.02233923. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=189, baseline 0.1528840528, candidate 0.1358295186. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an equally spaced triple]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03052359, 0.01364847, 0.003483719, 0.02233923. Score 0.0034837187662487. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25379 and 25380. |

Ordinary decision code 67. Equivalent UAD sphere point (0.86821705426357, 0.49612403100775, 0.0077519379844961).

## Phase 25379

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25378](#phase-25378) · [Earlier phase 22379](../../question_series/browse/circle_compression.md#phase-22379) (incomplete) · Follow [25381](#phase-25381)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15897435897436 | 65 | Clue absent 24/90, present 7/65; direction -1. |
| Evaluation rate difference | pass | 0.32291666666667 | 80 | Clue absent 31/96, present 0/80; direction -1. |
| Matched evaluation difference | pass | 0.25316455696203 | 157 | Matched 157/176 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.31041666666667 | 80 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 24/90, present 7/65; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.31041666666667. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25381. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25380

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25378](#phase-25378) · [Earlier phase 22380](../../question_series/browse/circle_sphere.md#phase-22380) (four_fail) · Follow [25382](#phase-25382)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 1 | Clue absent 2/6, present 1/1; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 6/13, present 0/0; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/13 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 2/6, present 1/1; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25382. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25381

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25379](#phase-25379) · [Earlier phase 22381](../../question_series/browse/circle_erasure.md#phase-22381) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 176 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 176 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 176 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 176 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 176 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 176 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25382

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25380](#phase-25380) · [Earlier phase 22382](../../question_series/browse/circle_overlap.md#phase-22382) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 13 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 13 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 13 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 13 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 13 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 13 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25383

Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22383](../../question_series/browse/circle_enrichment.md#phase-22383) · [Earlier phase 22383](../../question_series/browse/circle_enrichment.md#phase-22383) (incomplete) · Follow [25384](#phase-25384) / [25385](#phase-25385)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 162 cases, minimum required support 0. |
| Evaluation Brier loss | insufficient | — | 1 | Evaluation. Scored 189 cases, minimum required support 1. |
| Evaluation squared angular loss | insufficient | — | 1 | Evaluation angular loss. Scored 189 cases, minimum required support 1. |
| Weakest evaluation block, Brier loss | insufficient | — | 1 | Four block gains unscored, unscored, 0.0005522388, -0.003054294. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, 0.0005522388, -0.003054294. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25384 and 25385. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25384

Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25383](#phase-25383) · [Earlier phase 22384](../../question_series/browse/circle_compression.md#phase-22384) (incomplete) · Follow [25386](#phase-25386)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.045454545454545 | 22 | Clue absent 1/22, present 0/133; direction -1. |
| Evaluation rate difference | pass | 0.19047619047619 | 21 | Clue absent 4/21, present 0/150; direction -1. |
| Matched evaluation difference | pass | 0.25 | 157 | Matched 157/171 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.14285714285714 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 1/22, present 0/133; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.14285714285714. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25386. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 25385

Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25383](#phase-25383) · [Earlier phase 22385](../../question_series/browse/circle_sphere.md#phase-22385) (four_fail) · Follow [25387](#phase-25387)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 1 | Clue absent 4/6, present 0/1; direction -1. |
| Evaluation rate difference | pass | 0.53846153846154 | 5 | Clue absent 7/13, present 0/5; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/18 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.33846153846154 | 5 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 7/13, present 0/5; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.33846153846154. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25387. |

Ordinary decision code 70. Equivalent UAD sphere point (0.69135802469136, 0.69135802469136, 0.20987654320988).

## Phase 25386

Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25384](#phase-25384) · [Earlier phase 22386](../../question_series/browse/circle_erasure.md#phase-22386) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0012110439132804 | 9 | Ordinary brier. N=171, baseline 0.02185233142, candidate 0.02306337533. |
| Ordinary midpoint, log loss | fail | -0.032089569909574 | 9 | Ordinary log. N=171, baseline 0.08652180946, candidate 0.1186113794. |
| Sphere midpoint, Brier loss | fail | -0.00097551290411881 | 9 | Sphere brier. N=171, baseline 0.02207791362, candidate 0.02305342653. |
| Sphere midpoint, log loss | fail | -0.028745880615473 | 9 | Sphere log. N=171, baseline 0.08968398651, candidate 0.1184298671. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=171, baseline 0.02185233142, candidate 0.02306337533. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=171, baseline 0.08968398651, candidate 0.1184298671. Score -0.028745880615473. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25387

Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25385](#phase-25385) · [Earlier phase 22387](../../question_series/browse/circle_overlap.md#phase-22387) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 18 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 18 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 18 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 18 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 18 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 18 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25388

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22388](../../question_series/browse/circle_enrichment.md#phase-22388) · [Earlier phase 22388](../../question_series/browse/circle_enrichment.md#phase-22388) (incomplete) · Follow [25389](#phase-25389) / [25390](#phase-25390)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 162 cases, minimum required support 0. |
| Evaluation Brier loss | insufficient | — | 1 | Evaluation. Scored 189 cases, minimum required support 1. |
| Evaluation squared angular loss | insufficient | — | 1 | Evaluation angular loss. Scored 189 cases, minimum required support 1. |
| Weakest evaluation block, Brier loss | insufficient | — | 1 | Four block gains unscored, unscored, 0.0006953118, 0.0319638. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, 0.0006953118, 0.0319638. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25389 and 25390. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25389

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25388](#phase-25388) · [Earlier phase 22389](../../question_series/browse/circle_compression.md#phase-22389) (incomplete) · Follow [25391](#phase-25391)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.4025974025974 | 22 | Clue absent 12/22, present 19/133; direction -1. |
| Evaluation rate difference | pass | 0.36952380952381 | 21 | Clue absent 10/21, present 16/150; direction -1. |
| Matched evaluation difference | pass | 0.41489361702128 | 157 | Matched 157/171 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.32190476190476 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 12/22, present 19/133; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.32190476190476. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25391. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25390

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25388](#phase-25388) · [Earlier phase 22390](../../question_series/browse/circle_sphere.md#phase-22390) (four_fail) · Follow [25392](#phase-25392)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 1 | Clue absent 2/6, present 1/1; direction +1. |
| Evaluation rate difference | pass | 0.53846153846154 | 5 | Clue absent 6/13, present 5/5; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/18 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.33846153846154 | 5 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 6/13, present 5/5; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.33846153846154. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25392. |

Ordinary decision code 70. Equivalent UAD sphere point (0.69135802469136, 0.69135802469136, 0.20987654320988).

## Phase 25391

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25389](#phase-25389) · [Earlier phase 22391](../../question_series/browse/circle_erasure.md#phase-22391) (mixed)

**Conclusion** · Supported — Ordinary midpoint, log loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss, Sphere midpoint, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -5.631045207366e-05 | 8 | Ordinary brier. N=171, baseline 0.1194784732, candidate 0.1195347836. |
| Ordinary midpoint, log loss | pass | 0.00014788245559061 | 8 | Ordinary log. N=171, baseline 0.4010215991, candidate 0.4008737166. |
| Sphere midpoint, Brier loss | fail | -5.4545902490183e-05 | 8 | Sphere brier. N=171, baseline 0.1196070423, candidate 0.1196615882. |
| Sphere midpoint, log loss | pass | 0.00016202029602252 | 8 | Sphere log. N=171, baseline 0.401155135, candidate 0.4009931147. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, log loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss, Sphere midpoint, Brier loss. Ordinary midpoint, Brier loss. Ordinary brier. N=171, baseline 0.1194784732, candidate 0.1195347836. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=171, baseline 0.401155135, candidate 0.4009931147. Score 0.00016202029602252. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 10. Equivalent UAD sphere point (0.24242424242424, 0.24242424242424, -0.93939393939394).

## Phase 25392

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25390](#phase-25390) · [Earlier phase 22392](../../question_series/browse/circle_overlap.md#phase-22392) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 18 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 18 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 18 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 18 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 18 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 18 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25393

Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22393](../../question_series/browse/circle_enrichment.md#phase-22393) · [Earlier phase 22393](../../question_series/browse/circle_enrichment.md#phase-22393) (incomplete) · Follow [25394](#phase-25394) / [25395](#phase-25395)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 162 cases, minimum required support 0. |
| Evaluation Brier loss | insufficient | — | 1 | Evaluation. Scored 189 cases, minimum required support 1. |
| Evaluation squared angular loss | insufficient | — | 1 | Evaluation angular loss. Scored 189 cases, minimum required support 1. |
| Weakest evaluation block, Brier loss | insufficient | — | 1 | Four block gains unscored, unscored, unscored, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25394 and 25395. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25394

Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25393](#phase-25393) · [Earlier phase 22394](../../question_series/browse/circle_compression.md#phase-22394) (incomplete) · Follow [25396](#phase-25396)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.125 | 24 | Clue absent 3/24, present 0/133; direction -1. |
| Evaluation rate difference | pass | 0.25925925925926 | 27 | Clue absent 7/27, present 0/151; direction -1. |
| Matched evaluation difference | pass | 0.3015873015873 | 98 | Matched 98/178 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.22222222222222 | 27 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 3/24, present 0/133; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.22222222222222. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25396. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25395

Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25393](#phase-25393) · [Earlier phase 22395](../../question_series/browse/circle_sphere.md#phase-22395) (four_fail) · Follow [25397](#phase-25397)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 1 | Clue absent 2/4, present 0/1; direction -1. |
| Evaluation rate difference | insufficient | — | 4 | Clue absent 4/7, present 0/4; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/11 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 4 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 2/4, present 0/1; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25397. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25396

Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25394](#phase-25394) · [Earlier phase 22396](../../question_series/browse/circle_erasure.md#phase-22396) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0018465504465916 | 15 | Ordinary brier. N=178, baseline 0.03408823812, candidate 0.03224168768. |
| Ordinary midpoint, log loss | pass | 0.0089560051771862 | 15 | Ordinary log. N=178, baseline 0.1193514528, candidate 0.1103954476. |
| Sphere midpoint, Brier loss | pass | 0.0014543792870839 | 15 | Sphere brier. N=178, baseline 0.03470549013, candidate 0.03325111084. |
| Sphere midpoint, log loss | pass | 0.0075249863911017 | 15 | Sphere log. N=178, baseline 0.1224456444, candidate 0.114920658. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=178, baseline 0.03408823812, candidate 0.03224168768. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an equally spaced triple]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=178, baseline 0.1224456444, candidate 0.114920658. Score 0.0075249863911017. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25397

Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25395](#phase-25395) · [Earlier phase 22397](../../question_series/browse/circle_overlap.md#phase-22397) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 11 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 11 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 11 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 11 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 11 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a neighboring pair 30° apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 11 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25398

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22398](../../question_series/browse/circle_enrichment.md#phase-22398) · [Earlier phase 22398](../../question_series/browse/circle_enrichment.md#phase-22398) (incomplete) · Follow [25399](#phase-25399) / [25400](#phase-25400)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 162 cases, minimum required support 0. |
| Evaluation Brier loss | insufficient | — | 1 | Evaluation. Scored 189 cases, minimum required support 1. |
| Evaluation squared angular loss | insufficient | — | 1 | Evaluation angular loss. Scored 189 cases, minimum required support 1. |
| Weakest evaluation block, Brier loss | insufficient | — | 1 | Four block gains unscored, unscored, unscored, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25399 and 25400. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25399

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25398](#phase-25398) · [Earlier phase 22399](../../question_series/browse/circle_compression.md#phase-22399) (incomplete) · Follow [25401](#phase-25401)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.35714285714286 | 24 | Clue absent 12/24, present 19/133; direction -1. |
| Evaluation rate difference | pass | 0.36889870002453 | 27 | Clue absent 13/27, present 17/151; direction -1. |
| Matched evaluation difference | pass | 0.17600373482726 | 98 | Matched 98/178 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.33186166298749 | 27 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 12/24, present 19/133; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.33186166298749. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25401. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25400

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25398](#phase-25398) · [Earlier phase 22400](../../question_series/browse/circle_sphere.md#phase-22400) (four_fail) · Follow [25402](#phase-25402)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 1 | Clue absent 2/4, present 1/1; direction +1. |
| Evaluation rate difference | insufficient | — | 4 | Clue absent 3/7, present 4/4; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/11 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 4 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 2/4, present 1/1; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25402. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25401

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25399](#phase-25399) · [Earlier phase 22401](../../question_series/browse/circle_erasure.md#phase-22401) (four_pass)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0073419993363326 | 15 | Ordinary brier. N=178, baseline 0.128297437, candidate 0.1209554377. |
| Ordinary midpoint, log loss | pass | 0.024816342766135 | 15 | Ordinary log. N=178, baseline 0.4209413808, candidate 0.3961250381. |
| Sphere midpoint, Brier loss | pass | 0.008040442527598 | 15 | Sphere brier. N=178, baseline 0.1285498103, candidate 0.1205093678. |
| Sphere midpoint, log loss | pass | 0.027726685740727 | 15 | Sphere log. N=178, baseline 0.4213895351, candidate 0.3936628494. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=178, baseline 0.128297437, candidate 0.1209554377. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an equally spaced triple]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=178, baseline 0.4213895351, candidate 0.3936628494. Score 0.027726685740727. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25402

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25400](#phase-25400) · [Earlier phase 22402](../../question_series/browse/circle_overlap.md#phase-22402) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 11 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 11 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 11 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 11 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 11 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a neighboring pair 30° apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 11 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25403

Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22403](../../question_series/browse/circle_enrichment.md#phase-22403) · [Earlier phase 22403](../../question_series/browse/circle_enrichment.md#phase-22403) (mixed) · Follow [25404](#phase-25404) / [25405](#phase-25405)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 162 cases, minimum required support 0. |
| Evaluation Brier loss | insufficient | — | 1 | Evaluation. Scored 189 cases, minimum required support 1. |
| Evaluation squared angular loss | insufficient | — | 1 | Evaluation angular loss. Scored 189 cases, minimum required support 1. |
| Weakest evaluation block, Brier loss | insufficient | — | 1 | Four block gains unscored, unscored, unscored, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a pair one quarter-turn apart]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25404 and 25405. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25404

Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25403](#phase-25403) · [Earlier phase 22404](../../question_series/browse/circle_compression.md#phase-22404) (incomplete) · Follow [25406](#phase-25406)

**Conclusion** · Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.02027027027027 | 10 | Clue absent 0/10, present 3/148; direction +1. |
| Evaluation rate difference | fail | -0.096066252587992 | 15 | Clue absent 2/15, present 6/161; direction +1. |
| Matched evaluation difference | pass | 0.16031746031746 | 96 | Matched 96/176 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.16273291925466 | 15 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 0/10, present 3/148; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a pair one quarter-turn apart], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.16273291925466. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25406. |

Ordinary decision code 3. Equivalent UAD sphere point (0, 0.65753424657534, -0.75342465753425).

## Phase 25405

Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25403](#phase-25403) · [Earlier phase 22405](../../question_series/browse/circle_sphere.md#phase-22405) (incomplete) · Follow [25407](#phase-25407)

**Conclusion** · Supported — Matched evaluation difference. Insufficient — Calibration rate difference, Evaluation rate difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 1 | Clue absent 2/3, present 0/1; direction -1. |
| Evaluation rate difference | insufficient | — | 4 | Clue absent 2/4, present 1/9; direction -1. |
| Matched evaluation difference | pass | 0.25 | 8 | Matched 8/13 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 4 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Matched evaluation difference. Insufficient — Calibration rate difference, Evaluation rate difference, Worst single label flip. Matched evaluation difference. Matched 8/13 evaluation cases on the two remaining clues. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a pair one quarter-turn apart], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25407. |

Ordinary decision code 77. Equivalent UAD sphere point (0.83660130718954, 0.52287581699346, 0.16339869281046).

## Phase 25406

Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25404](#phase-25404) · [Earlier phase 22406](../../question_series/browse/circle_erasure.md#phase-22406) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00036747970693889 | 10 | Ordinary brier. N=176, baseline 0.04370714058, candidate 0.04333966088. |
| Ordinary midpoint, log loss | pass | 0.0085139114743123 | 10 | Ordinary log. N=176, baseline 0.190287594, candidate 0.1817736826. |
| Sphere midpoint, Brier loss | pass | 0.00036865465481565 | 10 | Sphere brier. N=176, baseline 0.04372462149, candidate 0.04335596684. |
| Sphere midpoint, log loss | pass | 0.0087169878087997 | 10 | Sphere log. N=176, baseline 0.190560801, candidate 0.1818438132. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=176, baseline 0.04370714058, candidate 0.04333966088. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an equally spaced triple]. Third clue [a pair one quarter-turn apart]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=176, baseline 0.190560801, candidate 0.1818438132. Score 0.0087169878087997. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25407

Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25405](#phase-25405) · [Earlier phase 22407](../../question_series/browse/circle_overlap.md#phase-22407) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 13 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 13 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 13 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 13 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 13 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [four or more marked directions]. Third clue [a pair one quarter-turn apart]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 13 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25408

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22408](../../question_series/browse/circle_enrichment.md#phase-22408) · [Earlier phase 22408](../../question_series/browse/circle_enrichment.md#phase-22408) (incomplete) · Follow [25409](#phase-25409) / [25410](#phase-25410)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 0 | Cross-fitted calibration. Scored 162 cases, minimum required support 0. |
| Evaluation Brier loss | insufficient | — | 3 | Evaluation. Scored 189 cases, minimum required support 3. |
| Evaluation squared angular loss | insufficient | — | 3 | Evaluation angular loss. Scored 189 cases, minimum required support 3. |
| Weakest evaluation block, Brier loss | insufficient | — | 3 | Four block gains unscored, unscored, unscored, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an equally spaced triple]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25409 and 25410. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25409

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25408](#phase-25408) · [Earlier phase 22409](../../question_series/browse/circle_compression.md#phase-22409) (incomplete) · Follow [25411](#phase-25411)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16112489660877 | 65 | Clue absent 25/93, present 7/65; direction -1. |
| Evaluation rate difference | pass | 0.3125 | 80 | Clue absent 30/96, present 0/80; direction -1. |
| Matched evaluation difference | pass | 0.25 | 158 | Matched 158/176 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.3 | 80 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 25/93, present 7/65; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25411. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25410

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25408](#phase-25408) · [Earlier phase 22410](../../question_series/browse/circle_sphere.md#phase-22410) (incomplete) · Follow [25412](#phase-25412)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 1 | Clue absent 1/3, present 1/1; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 7/13, present 0/0; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/13 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 1/3, present 1/1; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25412. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25411

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25409](#phase-25409) · [Earlier phase 22411](../../question_series/browse/circle_erasure.md#phase-22411) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 176 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 176 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 176 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 176 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 176 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 176 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25412

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25410](#phase-25410) · [Earlier phase 22412](../../question_series/browse/circle_overlap.md#phase-22412) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 13 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 13 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 13 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 13 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 13 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 13 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25413

Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22413](../../question_series/browse/circle_enrichment.md#phase-22413) · [Earlier phase 22413](../../question_series/browse/circle_enrichment.md#phase-22413) (incomplete) · Follow [25414](#phase-25414) / [25415](#phase-25415)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 1 | Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| Evaluation Brier loss | insufficient | — | 4 | Evaluation. Scored 189 cases, minimum required support 4. |
| Evaluation squared angular loss | insufficient | — | 4 | Evaluation angular loss. Scored 189 cases, minimum required support 4. |
| Weakest evaluation block, Brier loss | insufficient | — | 4 | Four block gains unscored, unscored, unscored, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [four or more marked directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25414 and 25415. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25414

Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25413](#phase-25413) · [Earlier phase 22414](../../question_series/browse/circle_compression.md#phase-22414) (incomplete) · Follow [25416](#phase-25416)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 4 | Clue absent 2/4, present 1/150; direction -1. |
| Evaluation rate difference | pass | 0.54703832752613 | 7 | Clue absent 4/7, present 4/164; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/171 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.40418118466899 | 7 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 4/7, present 4/164; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.40418118466899. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25416. |

Ordinary decision code 70. Equivalent UAD sphere point (0.69135802469136, 0.69135802469136, 0.20987654320988).

## Phase 25415

Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25413](#phase-25413) · [Earlier phase 22415](../../question_series/browse/circle_sphere.md#phase-22415) (four_fail) · Follow [25417](#phase-25417)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 4 | Clue absent 2/4, present 0/4; direction -1. |
| Evaluation rate difference | pass | 0.27272727272727 | 7 | Clue absent 3/11, present 0/7; direction -1. |
| Matched evaluation difference | pass | 0.25 | 9 | Matched 9/18 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.12987012987013 | 7 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Evaluation rate difference. Clue absent 3/11, present 0/7; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.12987012987013. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25417. |

Ordinary decision code 67. Equivalent UAD sphere point (0.86821705426357, 0.49612403100775, 0.0077519379844961).

## Phase 25416

Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25414](#phase-25414) · [Earlier phase 22416](../../question_series/browse/circle_erasure.md#phase-22416) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 171 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 171 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 171 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 171 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 171 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an antipodal pair]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 171 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25417

Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25415](#phase-25415) · [Earlier phase 22417](../../question_series/browse/circle_overlap.md#phase-22417) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 18 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 18 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 18 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 18 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 18 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 18 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25418

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22418](../../question_series/browse/circle_enrichment.md#phase-22418) · [Earlier phase 22418](../../question_series/browse/circle_enrichment.md#phase-22418) (incomplete) · Follow [25419](#phase-25419) / [25420](#phase-25420)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 2 | Cross-fitted calibration. Scored 162 cases, minimum required support 2. |
| Evaluation Brier loss | insufficient | — | 3 | Evaluation. Scored 189 cases, minimum required support 3. |
| Evaluation squared angular loss | insufficient | — | 3 | Evaluation angular loss. Scored 189 cases, minimum required support 3. |
| Weakest evaluation block, Brier loss | insufficient | — | 3 | Four block gains unscored, unscored, unscored, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25419 and 25420. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25419

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25418](#phase-25418) · [Earlier phase 22419](../../question_series/browse/circle_compression.md#phase-22419) (incomplete) · Follow [25421](#phase-25421)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.37271317829457 | 25 | Clue absent 13/25, present 19/129; direction -1. |
| Evaluation rate difference | pass | 0.3152380952381 | 21 | Clue absent 9/21, present 17/150; direction -1. |
| Matched evaluation difference | pass | 0.41489361702128 | 157 | Matched 157/171 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.26761904761905 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 13/25, present 19/129; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.26761904761905. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25421. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25420

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25418](#phase-25418) · [Earlier phase 22420](../../question_series/browse/circle_sphere.md#phase-22420) (mixed) · Follow [25422](#phase-25422)

**Conclusion** · Failed — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 3 | Clue absent 1/3, present 1/5; direction -1. |
| Evaluation rate difference | fail | -0.26153846153846 | 5 | Clue absent 7/13, present 4/5; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/18 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.46153846153846 | 5 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 7/13, present 4/5; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.46153846153846. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25422. |

Ordinary decision code 60. Equivalent UAD sphere point (0.70588235294118, 0.70588235294118, 0.058823529411765).

## Phase 25421

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25419](#phase-25419) · [Earlier phase 22421](../../question_series/browse/circle_erasure.md#phase-22421) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 171 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 171 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 171 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 171 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 171 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 171 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25422

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25420](#phase-25420) · [Earlier phase 22422](../../question_series/browse/circle_overlap.md#phase-22422) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 18 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 18 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 18 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 18 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 18 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [four or more marked directions]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 18 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).
