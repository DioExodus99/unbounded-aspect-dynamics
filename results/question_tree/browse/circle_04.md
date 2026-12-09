# Conflicting circular answers · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25423

Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22423](../../question_series/browse/circle_enrichment.md#phase-22423) · [Earlier phase 22423](../../question_series/browse/circle_enrichment.md#phase-22423) (incomplete) · Follow [25424](#phase-25424) / [25425](#phase-25425)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 1 | Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| Evaluation Brier loss | insufficient | — | 2 | Evaluation. Scored 189 cases, minimum required support 2. |
| Evaluation squared angular loss | insufficient | — | 2 | Evaluation angular loss. Scored 189 cases, minimum required support 2. |
| Weakest evaluation block, Brier loss | insufficient | — | 2 | Four block gains unscored, unscored, unscored, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [four or more marked directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25424 and 25425. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25424

Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25423](#phase-25423) · [Earlier phase 22424](../../question_series/browse/circle_compression.md#phase-22424) (incomplete) · Follow [25426](#phase-25426)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 4 | Clue absent 2/4, present 1/152; direction -1. |
| Evaluation rate difference | pass | 0.39285714285714 | 12 | Clue absent 5/12, present 4/168; direction -1. |
| Matched evaluation difference | pass | 0.27380952380952 | 102 | Matched 102/180 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.30952380952381 | 12 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Evaluation rate difference. Clue absent 5/12, present 4/168; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.30952380952381. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25426. |

Ordinary decision code 67. Equivalent UAD sphere point (0.86821705426357, 0.49612403100775, 0.0077519379844961).

## Phase 25425

Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25423](#phase-25423) · [Earlier phase 22425](../../question_series/browse/circle_sphere.md#phase-22425) (four_fail) · Follow [25427](#phase-25427)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 2 | Clue absent 2/4, present 0/2; direction -1. |
| Evaluation rate difference | insufficient | — | 3 | Clue absent 2/6, present 0/3; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/9 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 3 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 2/4, present 0/2; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25427. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25426

Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25424](#phase-25424) · [Earlier phase 22426](../../question_series/browse/circle_erasure.md#phase-22426) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 180 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 180 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 180 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 180 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 180 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an antipodal pair]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 180 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25427

Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25425](#phase-25425) · [Earlier phase 22427](../../question_series/browse/circle_overlap.md#phase-22427) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 9 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 9 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 9 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 9 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 9 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an antipodal pair]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 9 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25428

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22428](../../question_series/browse/circle_enrichment.md#phase-22428) · [Earlier phase 22428](../../question_series/browse/circle_enrichment.md#phase-22428) (incomplete) · Follow [25429](#phase-25429) / [25430](#phase-25430)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 1 | Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| Evaluation Brier loss | insufficient | — | 3 | Evaluation. Scored 189 cases, minimum required support 3. |
| Evaluation squared angular loss | insufficient | — | 3 | Evaluation angular loss. Scored 189 cases, minimum required support 3. |
| Weakest evaluation block, Brier loss | insufficient | — | 3 | Four block gains unscored, unscored, unscored, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25429 and 25430. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25429

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25428](#phase-25428) · [Earlier phase 22429](../../question_series/browse/circle_compression.md#phase-22429) (incomplete) · Follow [25431](#phase-25431)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.38259541984733 | 25 | Clue absent 13/25, present 18/131; direction -1. |
| Evaluation rate difference | pass | 0.34666666666667 | 30 | Clue absent 14/30, present 18/150; direction -1. |
| Matched evaluation difference | pass | 0.15700483091787 | 102 | Matched 102/180 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.31333333333333 | 30 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 13/25, present 18/131; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.31333333333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25431. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25430

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25428](#phase-25428) · [Earlier phase 22430](../../question_series/browse/circle_sphere.md#phase-22430) (four_fail) · Follow [25432](#phase-25432)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 3 | Clue absent 1/3, present 2/3; direction +1. |
| Evaluation rate difference | insufficient | — | 4 | Clue absent 2/4, present 3/5; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/9 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 4 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 1/3, present 2/3; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25432. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25431

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25429](#phase-25429) · [Earlier phase 22431](../../question_series/browse/circle_erasure.md#phase-22431) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0080006739314706 | 16 | Ordinary brier. N=180, baseline 0.1334964456, candidate 0.1254957716. |
| Ordinary midpoint, log loss | pass | 0.027913906086164 | 16 | Ordinary log. N=180, baseline 0.4330909753, candidate 0.4051770692. |
| Sphere midpoint, Brier loss | pass | 0.0089570291480474 | 16 | Sphere brier. N=180, baseline 0.1337219869, candidate 0.1247649577. |
| Sphere midpoint, log loss | pass | 0.032052412025958 | 16 | Sphere log. N=180, baseline 0.433461053, candidate 0.401408641. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=180, baseline 0.1334964456, candidate 0.1254957716. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an equally spaced triple]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=180, baseline 0.433461053, candidate 0.401408641. Score 0.032052412025958. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25432

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25430](#phase-25430) · [Earlier phase 22432](../../question_series/browse/circle_overlap.md#phase-22432) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 9 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 9 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 9 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 9 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 9 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an equally spaced triple]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 9 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25433

Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22433](../../question_series/browse/circle_enrichment.md#phase-22433) · [Earlier phase 22433](../../question_series/browse/circle_enrichment.md#phase-22433) (four_fail) · Follow [25434](#phase-25434) / [25435](#phase-25435)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 1 | Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| Evaluation Brier loss | insufficient | — | 2 | Evaluation. Scored 189 cases, minimum required support 2. |
| Evaluation squared angular loss | insufficient | — | 2 | Evaluation angular loss. Scored 189 cases, minimum required support 2. |
| Weakest evaluation block, Brier loss | insufficient | — | 2 | Four block gains unscored, unscored, 0.001997356, 0.004151218. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [four or more marked directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, 0.001997356, 0.004151218. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25434 and 25435. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25434

Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25433](#phase-25433) · [Earlier phase 22434](../../question_series/browse/circle_compression.md#phase-22434) (incomplete) · Follow [25436](#phase-25436)

**Conclusion** · Failed — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 2 | Clue absent 0/2, present 0/142; direction +1. |
| Evaluation rate difference | fail | 0 | 5 | Clue absent 0/5, present 0/150; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/155 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.2 | 5 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 0/5, present 0/150; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.2. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25436. |

Ordinary decision code 60. Equivalent UAD sphere point (0.70588235294118, 0.70588235294118, 0.058823529411765).

## Phase 25435

Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25433](#phase-25433) · [Earlier phase 22435](../../question_series/browse/circle_sphere.md#phase-22435) (mixed) · Follow [25437](#phase-25437)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.58333333333333 | 6 | Clue absent 4/6, present 1/12; direction -1. |
| Evaluation rate difference | pass | 0.34798534798535 | 13 | Clue absent 7/13, present 4/21; direction -1. |
| Matched evaluation difference | insufficient | — | 9 | Matched 9/34 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.27106227106227 | 13 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 4/6, present 1/12; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.27106227106227. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25437. |

Ordinary decision code 43. Equivalent UAD sphere point (0.49612403100775, 0.86821705426357, 0.0077519379844961).

## Phase 25436

Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25434](#phase-25434) · [Earlier phase 22436](../../question_series/browse/circle_erasure.md#phase-22436) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 155 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 155 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 155 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 155 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 155 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 155 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25437

Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25435](#phase-25435) · [Earlier phase 22437](../../question_series/browse/circle_overlap.md#phase-22437) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 34 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 34 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 34 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 34 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 34 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 34 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25438

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22438](../../question_series/browse/circle_enrichment.md#phase-22438) · [Earlier phase 22438](../../question_series/browse/circle_enrichment.md#phase-22438) (four_fail) · Follow [25439](#phase-25439) / [25440](#phase-25440)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 1 | Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| Evaluation Brier loss | insufficient | — | 2 | Evaluation. Scored 189 cases, minimum required support 2. |
| Evaluation squared angular loss | insufficient | — | 2 | Evaluation angular loss. Scored 189 cases, minimum required support 2. |
| Weakest evaluation block, Brier loss | insufficient | — | 2 | Four block gains unscored, unscored, -0.006928731, -0.001471087. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [four or more marked directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, -0.006928731, -0.001471087. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25439 and 25440. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25439

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25438](#phase-25438) · [Earlier phase 22439](../../question_series/browse/circle_compression.md#phase-22439) (incomplete) · Follow [25441](#phase-25441)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 2 | Clue absent 2/2, present 22/142; direction -1. |
| Evaluation rate difference | pass | 0.89333333333333 | 5 | Clue absent 5/5, present 16/150; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/155 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.69333333333333 | 5 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 5/5, present 16/150; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.69333333333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25441. |

Ordinary decision code 70. Equivalent UAD sphere point (0.69135802469136, 0.69135802469136, 0.20987654320988).

## Phase 25440

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25438](#phase-25438) · [Earlier phase 22440](../../question_series/browse/circle_sphere.md#phase-22440) (four_fail) · Follow [25442](#phase-25442)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.33333333333333 | 6 | Clue absent 2/6, present 8/12; direction +1. |
| Evaluation rate difference | fail | 0.014652014652015 | 13 | Clue absent 6/13, present 10/21; direction +1. |
| Matched evaluation difference | insufficient | — | 9 | Matched 9/34 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.062271062271062 | 13 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 2/6, present 8/12; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.062271062271062. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25442. |

Ordinary decision code 33. Equivalent UAD sphere point (0.44036697247706, 0.88073394495413, -0.1743119266055).

## Phase 25441

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25439](#phase-25439) · [Earlier phase 22441](../../question_series/browse/circle_erasure.md#phase-22441) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 155 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 155 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 155 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 155 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 155 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 155 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25442

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25440](#phase-25440) · [Earlier phase 22442](../../question_series/browse/circle_overlap.md#phase-22442) (four_pass)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 34 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 34 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 34 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 34 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 34 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 34 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25443

Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22443](../../question_series/browse/circle_enrichment.md#phase-22443) · [Earlier phase 22443](../../question_series/browse/circle_enrichment.md#phase-22443) (incomplete) · Follow [25444](#phase-25444) / [25445](#phase-25445)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 2 | Cross-fitted calibration. Scored 162 cases, minimum required support 2. |
| Evaluation Brier loss | insufficient | — | 4 | Evaluation. Scored 189 cases, minimum required support 4. |
| Evaluation squared angular loss | insufficient | — | 4 | Evaluation angular loss. Scored 189 cases, minimum required support 4. |
| Weakest evaluation block, Brier loss | insufficient | — | 4 | Four block gains unscored, unscored, unscored, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [four or more marked directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25444 and 25445. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25444

Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25443](#phase-25443) · [Earlier phase 22444](../../question_series/browse/circle_compression.md#phase-22444) (incomplete) · Follow [25446](#phase-25446)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 4 | Clue absent 2/4, present 1/154; direction -1. |
| Evaluation rate difference | pass | 0.24933545986178 | 11 | Clue absent 3/11, present 4/171; direction -1. |
| Matched evaluation difference | pass | 0.25541125541126 | 102 | Matched 102/182 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.15842636895268 | 11 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Evaluation rate difference. Clue absent 3/11, present 4/171; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.15842636895268. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25446. |

Ordinary decision code 67. Equivalent UAD sphere point (0.86821705426357, 0.49612403100775, 0.0077519379844961).

## Phase 25445

Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25443](#phase-25443) · [Earlier phase 22445](../../question_series/browse/circle_sphere.md#phase-22445) (incomplete) · Follow [25447](#phase-25447)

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
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25447. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25446

Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25444](#phase-25444) · [Earlier phase 22446](../../question_series/browse/circle_erasure.md#phase-22446) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 182 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 182 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 182 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 182 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 182 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an equally spaced triple]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 182 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25447

Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25445](#phase-25445) · [Earlier phase 22447](../../question_series/browse/circle_overlap.md#phase-22447) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 7 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 7 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 7 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 7 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 7 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a neighboring pair 30° apart]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 7 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25448

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22448](../../question_series/browse/circle_enrichment.md#phase-22448) · [Earlier phase 22448](../../question_series/browse/circle_enrichment.md#phase-22448) (incomplete) · Follow [25449](#phase-25449) / [25450](#phase-25450)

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
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an equally spaced triple]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25449 and 25450. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25449

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25448](#phase-25448) · [Earlier phase 22449](../../question_series/browse/circle_compression.md#phase-22449) (incomplete) · Follow [25451](#phase-25451)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16112489660877 | 65 | Clue absent 25/93, present 7/65; direction -1. |
| Evaluation rate difference | pass | 0.33333333333333 | 80 | Clue absent 34/102, present 0/80; direction -1. |
| Matched evaluation difference | pass | 0.27380952380952 | 162 | Matched 162/182 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.32083333333333 | 80 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 25/93, present 7/65; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.32083333333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25451. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25450

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25448](#phase-25448) · [Earlier phase 22450](../../question_series/browse/circle_sphere.md#phase-22450) (incomplete) · Follow [25452](#phase-25452)

**Conclusion** · Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 1 | Clue absent 1/3, present 1/1; direction +1. |
| Evaluation rate difference | insufficient | — | 0 | Clue absent 3/7, present 0/0; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/7 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 0 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 1/3, present 1/1; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25452. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25451

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25449](#phase-25449) · [Earlier phase 22451](../../question_series/browse/circle_erasure.md#phase-22451) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 182 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 182 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 182 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 182 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 182 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [four or more marked directions]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 182 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25452

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25450](#phase-25450) · [Earlier phase 22452](../../question_series/browse/circle_overlap.md#phase-22452) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 7 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 7 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 7 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 7 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 7 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [four or more marked directions]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 7 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25453

Conflicting circular answers · a single direction acceptable to every record · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22453](../../question_series/browse/circle_enrichment.md#phase-22453) · [Earlier phase 22453](../../question_series/browse/circle_enrichment.md#phase-22453) (four_fail) · Follow [25454](#phase-25454) / [25455](#phase-25455)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 1 | Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| Evaluation Brier loss | insufficient | — | 3 | Evaluation. Scored 189 cases, minimum required support 3. |
| Evaluation squared angular loss | insufficient | — | 3 | Evaluation angular loss. Scored 189 cases, minimum required support 3. |
| Weakest evaluation block, Brier loss | insufficient | — | 3 | Four block gains unscored, unscored, unscored, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25454 and 25455. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25454

Conflicting circular answers · a single direction acceptable to every record · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25453](#phase-25453) · [Earlier phase 22454](../../question_series/browse/circle_compression.md#phase-22454) (incomplete) · Follow [25456](#phase-25456)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12 | 25 | Clue absent 3/25, present 0/126; direction -1. |
| Evaluation rate difference | pass | 0.25925925925926 | 27 | Clue absent 7/27, present 0/145; direction -1. |
| Matched evaluation difference | pass | 0.21052631578947 | 165 | Matched 165/172 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.22222222222222 | 27 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 3/25, present 0/126; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.22222222222222. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25456. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25455

Conflicting circular answers · a single direction acceptable to every record · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25453](#phase-25453) · [Earlier phase 22455](../../question_series/browse/circle_sphere.md#phase-22455) (four_fail) · Follow [25457](#phase-25457)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 3 | Clue absent 2/3, present 0/8; direction -1. |
| Evaluation rate difference | pass | 0.57142857142857 | 7 | Clue absent 4/7, present 0/10; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/17 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.42857142857143 | 7 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 4/7, present 0/10; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.42857142857143. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25457. |

Ordinary decision code 70. Equivalent UAD sphere point (0.69135802469136, 0.69135802469136, 0.20987654320988).

## Phase 25456

Conflicting circular answers · a single direction acceptable to every record · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25454](#phase-25454) · [Earlier phase 22456](../../question_series/browse/circle_erasure.md#phase-22456) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 172 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 172 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 172 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 172 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 172 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [four or more marked directions]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 172 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25457

Conflicting circular answers · a single direction acceptable to every record · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25455](#phase-25455) · [Earlier phase 22457](../../question_series/browse/circle_overlap.md#phase-22457) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 17 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 17 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 17 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 17 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 17 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a neighboring pair 30° apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 17 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25458

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22458](../../question_series/browse/circle_enrichment.md#phase-22458) · [Earlier phase 22458](../../question_series/browse/circle_enrichment.md#phase-22458) (mixed) · Follow [25459](#phase-25459) / [25460](#phase-25460)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 1 | Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| Evaluation Brier loss | insufficient | — | 3 | Evaluation. Scored 189 cases, minimum required support 3. |
| Evaluation squared angular loss | insufficient | — | 3 | Evaluation angular loss. Scored 189 cases, minimum required support 3. |
| Weakest evaluation block, Brier loss | insufficient | — | 3 | Four block gains unscored, unscored, unscored, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25459 and 25460. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25459

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25458](#phase-25458) · [Earlier phase 22459](../../question_series/browse/circle_compression.md#phase-22459) (incomplete) · Follow [25461](#phase-25461)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.36920634920635 | 25 | Clue absent 13/25, present 19/126; direction -1. |
| Evaluation rate difference | pass | 0.39182630906769 | 27 | Clue absent 13/27, present 13/145; direction -1. |
| Matched evaluation difference | pass | 0.41254199328108 | 165 | Matched 165/172 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.35478927203065 | 27 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 13/25, present 19/126; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.35478927203065. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25461. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25460

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25458](#phase-25458) · [Earlier phase 22460](../../question_series/browse/circle_sphere.md#phase-22460) (mixed) · Follow [25462](#phase-25462)

**Conclusion** · Failed — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 3 | Clue absent 1/3, present 1/8; direction -1. |
| Evaluation rate difference | fail | -0.37142857142857 | 7 | Clue absent 3/7, present 8/10; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/17 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.51428571428571 | 7 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 3/7, present 8/10; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.51428571428571. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25462. |

Ordinary decision code 60. Equivalent UAD sphere point (0.70588235294118, 0.70588235294118, 0.058823529411765).

## Phase 25461

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25459](#phase-25459) · [Earlier phase 22461](../../question_series/browse/circle_erasure.md#phase-22461) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 172 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 172 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 172 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 172 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 172 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a neighboring pair 30° apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 172 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25462

Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25460](#phase-25460) · [Earlier phase 22462](../../question_series/browse/circle_overlap.md#phase-22462) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 17 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 17 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 17 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 17 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 17 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [four or more marked directions]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 17 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25463

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22463](../../question_series/browse/circle_enrichment.md#phase-22463) · [Earlier phase 22463](../../question_series/browse/circle_enrichment.md#phase-22463) (incomplete) · Follow [25464](#phase-25464) / [25465](#phase-25465)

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
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25464 and 25465. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25464

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25463](#phase-25463) · [Earlier phase 22464](../../question_series/browse/circle_compression.md#phase-22464) (incomplete) · Follow [25466](#phase-25466)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 3 | Clue absent 2/3, present 0/5; direction -1. |
| Evaluation rate difference | pass | 0.4 | 6 | Clue absent 4/10, present 0/6; direction -1. |
| Matched evaluation difference | insufficient | — | 6 | Matched 6/16 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.23333333333333 | 6 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 4/10, present 0/6; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.23333333333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25466. |

Ordinary decision code 70. Equivalent UAD sphere point (0.69135802469136, 0.69135802469136, 0.20987654320988).

## Phase 25465

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25463](#phase-25463) · [Earlier phase 22465](../../question_series/browse/circle_sphere.md#phase-22465) (four_fail) · Follow [25467](#phase-25467)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12 | 25 | Clue absent 3/25, present 0/129; direction -1. |
| Evaluation rate difference | pass | 0.29166666666667 | 24 | Clue absent 7/24, present 0/149; direction -1. |
| Matched evaluation difference | pass | 0.29166666666667 | 95 | Matched 95/173 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.25 | 24 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 3/25, present 0/129; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.25. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25467. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25466

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25464](#phase-25464) · [Earlier phase 22466](../../question_series/browse/circle_erasure.md#phase-22466) (four_pass)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 16 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 16 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 16 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 16 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 16 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 16 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25467

Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25465](#phase-25465) · [Earlier phase 22467](../../question_series/browse/circle_overlap.md#phase-22467) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 173 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 173 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 173 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 173 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 173 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 173 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25468

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22468](../../question_series/browse/circle_enrichment.md#phase-22468) · [Earlier phase 22468](../../question_series/browse/circle_enrichment.md#phase-22468) (incomplete) · Follow [25469](#phase-25469) / [25470](#phase-25470)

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
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25469 and 25470. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25469

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25468](#phase-25468) · [Earlier phase 22469](../../question_series/browse/circle_compression.md#phase-22469) (incomplete) · Follow [25471](#phase-25471)

**Conclusion** · Failed — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 3 | Clue absent 1/3, present 1/5; direction -1. |
| Evaluation rate difference | fail | -0.2 | 6 | Clue absent 3/10, present 3/6; direction -1. |
| Matched evaluation difference | insufficient | — | 6 | Matched 6/16 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.36666666666667 | 6 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 3/10, present 3/6; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.36666666666667. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25471. |

Ordinary decision code 60. Equivalent UAD sphere point (0.70588235294118, 0.70588235294118, 0.058823529411765).

## Phase 25470

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25468](#phase-25468) · [Earlier phase 22470](../../question_series/browse/circle_sphere.md#phase-22470) (mixed) · Follow [25472](#phase-25472)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.37271317829457 | 25 | Clue absent 13/25, present 19/129; direction -1. |
| Evaluation rate difference | pass | 0.42086129753915 | 24 | Clue absent 13/24, present 18/149; direction -1. |
| Matched evaluation difference | pass | 0.25334821428571 | 95 | Matched 95/173 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.37919463087248 | 24 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 13/25, present 19/129; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.37919463087248. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25472. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25471

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25469](#phase-25469) · [Earlier phase 22471](../../question_series/browse/circle_erasure.md#phase-22471) (four_pass)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 16 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 16 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 16 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 16 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 16 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 16 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25472

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25470](#phase-25470) · [Earlier phase 22472](../../question_series/browse/circle_overlap.md#phase-22472) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0094852491719507 | 15 | Ordinary brier. N=173, baseline 0.1332762725, candidate 0.1237910234. |
| Ordinary midpoint, log loss | pass | 0.032045618825228 | 15 | Ordinary log. N=173, baseline 0.4333029345, candidate 0.4012573157. |
| Sphere midpoint, Brier loss | pass | 0.01052252723194 | 15 | Sphere brier. N=173, baseline 0.1335638461, candidate 0.1230413189. |
| Sphere midpoint, log loss | pass | 0.036621661105098 | 15 | Sphere log. N=173, baseline 0.4338058142, candidate 0.3971841531. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=173, baseline 0.1332762725, candidate 0.1237910234. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an equally spaced triple]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=173, baseline 0.4338058142, candidate 0.3971841531. Score 0.036621661105098. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
