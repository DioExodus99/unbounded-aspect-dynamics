# Conflicting circular answers · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25523

Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22523](../../question_series/browse/circle_enrichment.md#phase-22523) · [Earlier phase 22523](../../question_series/browse/circle_enrichment.md#phase-22523) (mixed) · Follow [25524](#phase-25524) / [25525](#phase-25525)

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
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [four or more marked directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25524 and 25525. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25524

Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25523](#phase-25523) · [Earlier phase 22524](../../question_series/browse/circle_compression.md#phase-22524) (incomplete) · Follow [25526](#phase-25526)

**Conclusion** · Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 2 | Clue absent 0/2, present 0/9; direction +1. |
| Evaluation rate difference | fail | -0.3 | 10 | Clue absent 3/10, present 0/11; direction +1. |
| Matched evaluation difference | fail | -0.26785714285714 | 21 | Matched 21/21 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.4 | 10 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Evaluation rate difference. Clue absent 3/10, present 0/11; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.4. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25526. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 25525

Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25523](#phase-25523) · [Earlier phase 22525](../../question_series/browse/circle_sphere.md#phase-22525) (mixed) · Follow [25527](#phase-25527)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.65977011494253 | 6 | Clue absent 4/6, present 1/145; direction -1. |
| Evaluation rate difference | pass | 0.475 | 8 | Clue absent 4/8, present 4/160; direction -1. |
| Matched evaluation difference | insufficient | — | 22 | Matched 22/168 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.35 | 8 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 4/6, present 1/145; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.35. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25527. |

Ordinary decision code 43. Equivalent UAD sphere point (0.49612403100775, 0.86821705426357, 0.0077519379844961).

## Phase 25526

Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25524](#phase-25524) · [Earlier phase 22526](../../question_series/browse/circle_erasure.md#phase-22526) (four_pass)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 21 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 21 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 21 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 21 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 21 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an equally spaced triple]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 21 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25527

Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25525](#phase-25525) · [Earlier phase 22527](../../question_series/browse/circle_overlap.md#phase-22527) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 168 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 168 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 168 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 168 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 168 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an antipodal pair]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 168 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25528

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22528](../../question_series/browse/circle_enrichment.md#phase-22528) · [Earlier phase 22528](../../question_series/browse/circle_enrichment.md#phase-22528) (mixed) · Follow [25529](#phase-25529) / [25530](#phase-25530)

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
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25529 and 25530. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25529

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25528](#phase-25528) · [Earlier phase 22529](../../question_series/browse/circle_compression.md#phase-22529) (incomplete) · Follow [25531](#phase-25531)

**Conclusion** · Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 2 | Clue absent 2/2, present 0/9; direction -1. |
| Evaluation rate difference | fail | -0.16666666666667 | 9 | Clue absent 6/12, present 6/9; direction -1. |
| Matched evaluation difference | fail | -0.22321428571429 | 21 | Matched 21/21 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.27777777777778 | 9 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Insufficient — Calibration rate difference. Evaluation rate difference. Clue absent 6/12, present 6/9; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.27777777777778. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25531. |

Ordinary decision code 54. Equivalent UAD sphere point (0.96, 0, -0.28).

## Phase 25530

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25528](#phase-25528) · [Earlier phase 22530](../../question_series/browse/circle_sphere.md#phase-22530) (mixed) · Follow [25532](#phase-25532)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.30153846153846 | 26 | Clue absent 12/26, present 20/125; direction -1. |
| Evaluation rate difference | pass | 0.35180572851806 | 22 | Clue absent 10/22, present 15/146; direction -1. |
| Matched evaluation difference | insufficient | — | 80 | Matched 80/168 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.30635118306351 | 22 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 12/26, present 20/125; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.30635118306351. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25532. |

Ordinary decision code 43. Equivalent UAD sphere point (0.49612403100775, 0.86821705426357, 0.0077519379844961).

## Phase 25531

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25529](#phase-25529) · [Earlier phase 22531](../../question_series/browse/circle_erasure.md#phase-22531) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 21 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 21 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 21 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 21 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 21 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [four or more marked directions]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 21 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25532

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25530](#phase-25530) · [Earlier phase 22532](../../question_series/browse/circle_overlap.md#phase-22532) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 168 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 168 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 168 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 168 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 168 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [four or more marked directions]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 168 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25533

Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22533](../../question_series/browse/circle_enrichment.md#phase-22533) · [Earlier phase 22533](../../question_series/browse/circle_enrichment.md#phase-22533) (four_fail) · Follow [25534](#phase-25534) / [25535](#phase-25535)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 1 | Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| Evaluation Brier loss | insufficient | — | 2 | Evaluation. Scored 189 cases, minimum required support 2. |
| Evaluation squared angular loss | insufficient | — | 2 | Evaluation angular loss. Scored 189 cases, minimum required support 2. |
| Weakest evaluation block, Brier loss | insufficient | — | 2 | Four block gains unscored, unscored, 0.01371164, 0.001129561. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [four or more marked directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, 0.01371164, 0.001129561. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25534 and 25535. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25534

Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25533](#phase-25533) · [Earlier phase 22534](../../question_series/browse/circle_compression.md#phase-22534) (incomplete) · Follow [25536](#phase-25536)

**Conclusion** · Failed — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 2 | Clue absent 0/2, present 0/86; direction +1. |
| Evaluation rate difference | fail | 0 | 5 | Clue absent 0/5, present 0/70; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/75 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.2 | 5 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 0/5, present 0/70; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.2. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25536. |

Ordinary decision code 60. Equivalent UAD sphere point (0.70588235294118, 0.70588235294118, 0.058823529411765).

## Phase 25535

Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25533](#phase-25533) · [Earlier phase 22535](../../question_series/browse/circle_sphere.md#phase-22535) (mixed) · Follow [25537](#phase-25537)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.65196078431373 | 6 | Clue absent 4/6, present 1/68; direction -1. |
| Evaluation rate difference | pass | 0.4988575780655 | 13 | Clue absent 7/13, present 4/101; direction -1. |
| Matched evaluation difference | insufficient | — | 9 | Matched 9/114 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.42193450114242 | 13 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 4/6, present 1/68; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.42193450114242. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25537. |

Ordinary decision code 43. Equivalent UAD sphere point (0.49612403100775, 0.86821705426357, 0.0077519379844961).

## Phase 25536

Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25534](#phase-25534) · [Earlier phase 22536](../../question_series/browse/circle_erasure.md#phase-22536) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 75 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 75 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 75 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 75 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 75 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 75 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25537

Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25535](#phase-25535) · [Earlier phase 22537](../../question_series/browse/circle_overlap.md#phase-22537) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 114 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 114 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 114 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 114 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 114 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 114 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25538

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22538](../../question_series/browse/circle_enrichment.md#phase-22538) · [Earlier phase 22538](../../question_series/browse/circle_enrichment.md#phase-22538) (four_pass) · Follow [25539](#phase-25539) / [25540](#phase-25540)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 1 | Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| Evaluation Brier loss | insufficient | — | 2 | Evaluation. Scored 189 cases, minimum required support 2. |
| Evaluation squared angular loss | insufficient | — | 2 | Evaluation angular loss. Scored 189 cases, minimum required support 2. |
| Weakest evaluation block, Brier loss | insufficient | — | 2 | Four block gains unscored, unscored, 0.01000532, 0.006505677. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [an equally spaced triple]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [four or more marked directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, 0.01000532, 0.006505677. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25539 and 25540. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25539

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25538](#phase-25538) · [Earlier phase 22539](../../question_series/browse/circle_compression.md#phase-22539) (incomplete) · Follow [25541](#phase-25541)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 2 | Clue absent 2/2, present 18/86; direction -1. |
| Evaluation rate difference | pass | 0.77142857142857 | 5 | Clue absent 5/5, present 16/70; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/75 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.57142857142857 | 5 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [an equally spaced triple]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 5/5, present 16/70; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.57142857142857. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25541. |

Ordinary decision code 70. Equivalent UAD sphere point (0.69135802469136, 0.69135802469136, 0.20987654320988).

## Phase 25540

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25538](#phase-25538) · [Earlier phase 22540](../../question_series/browse/circle_sphere.md#phase-22540) (mixed) · Follow [25542](#phase-25542)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15686274509804 | 6 | Clue absent 2/6, present 12/68; direction -1. |
| Evaluation rate difference | pass | 0.36252856054836 | 13 | Clue absent 6/13, present 10/101; direction -1. |
| Matched evaluation difference | insufficient | — | 9 | Matched 9/114 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.28560548362529 | 13 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [an equally spaced triple]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 2/6, present 12/68; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.28560548362529. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25542. |

Ordinary decision code 43. Equivalent UAD sphere point (0.49612403100775, 0.86821705426357, 0.0077519379844961).

## Phase 25541

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25539](#phase-25539) · [Earlier phase 22541](../../question_series/browse/circle_erasure.md#phase-22541) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 75 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 75 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 75 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 75 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [an equally spaced triple]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 75 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a neighboring pair 30° apart]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 75 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25542

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25540](#phase-25540) · [Earlier phase 22542](../../question_series/browse/circle_overlap.md#phase-22542) (four_pass)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 114 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 114 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 114 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 114 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [an equally spaced triple]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 114 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a pair one quarter-turn apart]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 114 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25543

Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22543](../../question_series/browse/circle_enrichment.md#phase-22543) · [Earlier phase 22543](../../question_series/browse/circle_enrichment.md#phase-22543) (four_pass) · Follow [25544](#phase-25544) / [25545](#phase-25545)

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
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [four or more marked directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25544 and 25545. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25544

Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25543](#phase-25543) · [Earlier phase 22544](../../question_series/browse/circle_compression.md#phase-22544) (incomplete) · Follow [25546](#phase-25546)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Insufficient — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 4 | Clue absent 2/4, present 1/29; direction -1. |
| Evaluation rate difference | pass | 0.16206896551724 | 10 | Clue absent 3/10, present 4/29; direction -1. |
| Matched evaluation difference | pass | 0.22380952380952 | 37 | Matched 37/39 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.062068965517241 | 10 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Insufficient — Calibration rate difference. Evaluation rate difference. Clue absent 3/10, present 4/29; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.062068965517241. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25546. |

Ordinary decision code 66. Equivalent UAD sphere point (0.91803278688525, 0.39344262295082, -0.049180327868853).

## Phase 25545

Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25543](#phase-25543) · [Earlier phase 22545](../../question_series/browse/circle_sphere.md#phase-22545) (mixed) · Follow [25547](#phase-25547)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 4 | Clue absent 2/4, present 0/125; direction -1. |
| Evaluation rate difference | pass | 0.5 | 8 | Clue absent 4/8, present 0/142; direction -1. |
| Matched evaluation difference | insufficient | — | 66 | Matched 66/150 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.375 | 8 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 4/8, present 0/142; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.375. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25547. |

Ordinary decision code 70. Equivalent UAD sphere point (0.69135802469136, 0.69135802469136, 0.20987654320988).

## Phase 25546

Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25544](#phase-25544) · [Earlier phase 22546](../../question_series/browse/circle_erasure.md#phase-22546) (four_pass)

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
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 39 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an equally spaced triple]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 39 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25547

Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25545](#phase-25545) · [Earlier phase 22547](../../question_series/browse/circle_overlap.md#phase-22547) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 150 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 150 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 150 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 150 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 150 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a neighboring pair 30° apart]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 150 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25548

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22548](../../question_series/browse/circle_enrichment.md#phase-22548) · [Earlier phase 22548](../../question_series/browse/circle_enrichment.md#phase-22548) (four_pass) · Follow [25549](#phase-25549) / [25550](#phase-25550)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0012836645772346 | 7 | Cross-fitted calibration. N=162, baseline 0.1586818348, candidate 0.1573981702. |
| Evaluation Brier loss | pass | 0.010015575515703 | 10 | Evaluation. N=189, baseline 0.1315625417, candidate 0.1215469662. |
| Evaluation squared angular loss | pass | 0.029945858834373 | 10 | Evaluation angular loss. N=189, baseline 0.3628731173, candidate 0.3329272585. |
| Weakest evaluation block, Brier loss | pass | 0.0026326493541283 | 10 | Four block gains 0.0216158, 0.003283026, 0.002632649, 0.01377311. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=162, baseline 0.1586818348, candidate 0.1573981702. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an equally spaced triple]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0216158, 0.003283026, 0.002632649, 0.01377311. Score 0.0026326493541283. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25549 and 25550. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25549

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25548](#phase-25548) · [Earlier phase 22549](../../question_series/browse/circle_compression.md#phase-22549) (incomplete) · Follow [25551](#phase-25551)

**Conclusion** · Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.034782608695652 | 10 | Clue absent 10/23, present 4/10; direction -1. |
| Evaluation rate difference | insufficient | — | 2 | Clue absent 21/37, present 0/2; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/39 evaluation cases on the two remaining clues. |
| Worst single label flip | insufficient | — | 2 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Failed — Calibration rate difference. Insufficient — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 10/23, present 4/10; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. Smallest directional difference after one feasible evaluation label flip. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25551. |

Ordinary decision code 26. Equivalent UAD sphere point (0.24242424242424, 0.96969696969697, 0.03030303030303).

## Phase 25550

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25548](#phase-25548) · [Earlier phase 22550](../../question_series/browse/circle_sphere.md#phase-22550) (four_fail) · Follow [25552](#phase-25552)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.14774951076321 | 56 | Clue absent 16/73, present 4/56; direction -1. |
| Evaluation rate difference | pass | 0.22222222222222 | 72 | Clue absent 16/72, present 0/78; direction -1. |
| Matched evaluation difference | pass | 0.19047619047619 | 141 | Matched 141/150 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.20833333333333 | 72 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 16/73, present 4/56; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an equally spaced triple], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.20833333333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25552. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25551

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25549](#phase-25549) · [Earlier phase 22551](../../question_series/browse/circle_erasure.md#phase-22551) (mixed)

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
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 39 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a neighboring pair 30° apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 39 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25552

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25550](#phase-25550) · [Earlier phase 22552](../../question_series/browse/circle_overlap.md#phase-22552) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00092941919504082 | 5 | Ordinary brier. N=150, baseline 0.09073088049, candidate 0.09166029969. |
| Ordinary midpoint, log loss | fail | -0.0025988665932702 | 5 | Ordinary log. N=150, baseline 0.3212620889, candidate 0.3238609555. |
| Sphere midpoint, Brier loss | fail | -0.00079404081199623 | 5 | Sphere brier. N=150, baseline 0.09040824009, candidate 0.0912022809. |
| Sphere midpoint, log loss | fail | -0.0018004657462395 | 5 | Sphere log. N=150, baseline 0.3196452831, candidate 0.3214457489. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=150, baseline 0.09073088049, candidate 0.09166029969. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a neighboring pair 30° apart]. Third clue [an equally spaced triple]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=150, baseline 0.3196452831, candidate 0.3214457489. Score -0.0018004657462395. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25553

Conflicting circular answers · a single direction acceptable to every record · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22553](../../question_series/browse/circle_enrichment.md#phase-22553) · [Earlier phase 22553](../../question_series/browse/circle_enrichment.md#phase-22553) (mixed) · Follow [25554](#phase-25554) / [25555](#phase-25555)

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
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [four or more marked directions]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, unscored, unscored, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25554 and 25555. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25554

Conflicting circular answers · a single direction acceptable to every record · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25553](#phase-25553) · [Earlier phase 22554](../../question_series/browse/circle_compression.md#phase-22554) (incomplete) · Follow [25556](#phase-25556)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 4 | Clue absent 2/4, present 1/83; direction -1. |
| Evaluation rate difference | pass | 0.38259441707718 | 7 | Clue absent 3/7, present 4/87; direction -1. |
| Matched evaluation difference | insufficient | — | 9 | Matched 9/94 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.23973727422003 | 7 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 3/7, present 4/87; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.23973727422003. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25556. |

Ordinary decision code 70. Equivalent UAD sphere point (0.69135802469136, 0.69135802469136, 0.20987654320988).

## Phase 25555

Conflicting circular answers · a single direction acceptable to every record · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25553](#phase-25553) · [Earlier phase 22555](../../question_series/browse/circle_sphere.md#phase-22555) (mixed) · Follow [25557](#phase-25557)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | insufficient | — | 4 | Clue absent 2/4, present 0/71; direction -1. |
| Evaluation rate difference | pass | 0.36363636363636 | 11 | Clue absent 4/11, present 0/84; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/95 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.27272727272727 | 11 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Insufficient — Calibration rate difference, Matched evaluation difference. Evaluation rate difference. Clue absent 4/11, present 0/84; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [four or more marked directions], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.27272727272727. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25557. |

Ordinary decision code 70. Equivalent UAD sphere point (0.69135802469136, 0.69135802469136, 0.20987654320988).

## Phase 25556

Conflicting circular answers · a single direction acceptable to every record · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25554](#phase-25554) · [Earlier phase 22556](../../question_series/browse/circle_erasure.md#phase-22556) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 94 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 94 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 94 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 94 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 94 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an antipodal pair]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 94 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25557

Conflicting circular answers · a single direction acceptable to every record · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25555](#phase-25555) · [Earlier phase 22557](../../question_series/browse/circle_overlap.md#phase-22557) (incomplete)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 4 | Ordinary brier. Scored 95 cases, minimum required support 4. |
| Ordinary midpoint, log loss | insufficient | — | 4 | Ordinary log. Scored 95 cases, minimum required support 4. |
| Sphere midpoint, Brier loss | insufficient | — | 4 | Sphere brier. Scored 95 cases, minimum required support 4. |
| Sphere midpoint, log loss | insufficient | — | 4 | Sphere log. Scored 95 cases, minimum required support 4. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 95 cases, minimum required support 4. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a neighboring pair 30° apart]. Third clue [four or more marked directions]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 95 cases, minimum required support 4. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25558

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22558](../../question_series/browse/circle_enrichment.md#phase-22558) · [Earlier phase 22558](../../question_series/browse/circle_enrichment.md#phase-22558) (four_pass) · Follow [25559](#phase-25559) / [25560](#phase-25560)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.012596701523793 | 8 | Cross-fitted calibration. N=162, baseline 0.1597960977, candidate 0.1471993962. |
| Evaluation Brier loss | pass | 0.0090970644527645 | 12 | Evaluation. N=189, baseline 0.1512852774, candidate 0.142188213. |
| Evaluation squared angular loss | pass | 0.029862155157962 | 12 | Evaluation angular loss. N=189, baseline 0.3959093691, candidate 0.366047214. |
| Weakest evaluation block, Brier loss | fail | -0.0067568339165626 | 12 | Four block gains -0.006756834, 0.007713324, 0.0009645624, 0.03137434. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=162, baseline 0.1597960977, candidate 0.1471993962. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.006756834, 0.007713324, 0.0009645624, 0.03137434. Score -0.0067568339165626. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25559 and 25560. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 25559

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25558](#phase-25558) · [Earlier phase 22559](../../question_series/browse/circle_compression.md#phase-22559) (incomplete) · Follow [25561](#phase-25561)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.39964788732394 | 16 | Clue absent 10/16, present 16/71; direction -1. |
| Evaluation rate difference | pass | 0.28745163073521 | 27 | Clue absent 13/27, present 13/67; direction -1. |
| Matched evaluation difference | pass | 0.32380952380952 | 87 | Matched 87/94 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.25041459369818 | 27 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 10/16, present 16/71; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.25041459369818. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25561. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25560

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25558](#phase-25558) · [Earlier phase 22560](../../question_series/browse/circle_sphere.md#phase-22560) (four_pass) · Follow [25562](#phase-25562)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.26984126984127 | 12 | Clue absent 4/12, present 4/63; direction -1. |
| Evaluation rate difference | pass | 0.33766233766234 | 7 | Clue absent 3/7, present 8/88; direction -1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/95 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.19480519480519 | 7 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 4/12, present 4/63; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.19480519480519. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25562. |

Ordinary decision code 43. Equivalent UAD sphere point (0.49612403100775, 0.86821705426357, 0.0077519379844961).

## Phase 25561

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25559](#phase-25559) · [Earlier phase 22561](../../question_series/browse/circle_erasure.md#phase-22561) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 94 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 94 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 94 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 94 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 94 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [four or more marked directions]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 94 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25562

Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25560](#phase-25560) · [Earlier phase 22562](../../question_series/browse/circle_overlap.md#phase-22562) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 1 | Ordinary brier. Scored 95 cases, minimum required support 1. |
| Ordinary midpoint, log loss | insufficient | — | 1 | Ordinary log. Scored 95 cases, minimum required support 1. |
| Sphere midpoint, Brier loss | insufficient | — | 1 | Sphere brier. Scored 95 cases, minimum required support 1. |
| Sphere midpoint, log loss | insufficient | — | 1 | Sphere log. Scored 95 cases, minimum required support 1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 95 cases, minimum required support 1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [four or more marked directions]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 95 cases, minimum required support 1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25563

Conflicting circular answers · a single direction acceptable to every record · [four or more marked directions] with [a neighboring pair 30° apart] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22563](../../question_series/browse/circle_enrichment.md#phase-22563) · [Earlier phase 22563](../../question_series/browse/circle_enrichment.md#phase-22563) (incomplete) · Follow [25564](#phase-25564) / [25565](#phase-25565)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 2 | Cross-fitted calibration. Scored 162 cases, minimum required support 2. |
| Evaluation Brier loss | insufficient | — | 0 | Evaluation. Scored 189 cases, minimum required support 0. |
| Evaluation squared angular loss | insufficient | — | 0 | Evaluation angular loss. Scored 189 cases, minimum required support 0. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains unscored, 0.02184758, 0.01328265, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · [four or more marked directions] with [a neighboring pair 30° apart] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, 0.02184758, 0.01328265, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25564 and 25565. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25564

Conflicting circular answers · a single direction acceptable to every record · [four or more marked directions] with [a neighboring pair 30° apart] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25563](#phase-25563) · [Earlier phase 22564](../../question_series/browse/circle_compression.md#phase-22564) (incomplete) · Follow [25566](#phase-25566)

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
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · [four or more marked directions] with [a neighboring pair 30° apart] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25566. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25565

Conflicting circular answers · a single direction acceptable to every record · [four or more marked directions] with [a neighboring pair 30° apart] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25563](#phase-25563) · [Earlier phase 22565](../../question_series/browse/circle_sphere.md#phase-22565) (four_pass) · Follow [25567](#phase-25567)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.17857142857143 | 28 | Clue absent 5/28, present 0/129; direction -1. |
| Evaluation rate difference | pass | 0.37931034482759 | 29 | Clue absent 11/29, present 0/151; direction -1. |
| Matched evaluation difference | pass | 0.37931034482759 | 102 | Matched 102/180 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.3448275862069 | 29 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · [four or more marked directions] with [a neighboring pair 30° apart] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 5/28, present 0/129; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.3448275862069. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25567. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25566

Conflicting circular answers · a single direction acceptable to every record · [four or more marked directions] with [a neighboring pair 30° apart] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25564](#phase-25564) · [Earlier phase 22566](../../question_series/browse/circle_erasure.md#phase-22566) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 9 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 9 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 9 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 9 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · [four or more marked directions] with [a neighboring pair 30° apart] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 9 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a pair one quarter-turn apart]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 9 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25567

Conflicting circular answers · a single direction acceptable to every record · [four or more marked directions] with [a neighboring pair 30° apart] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25565](#phase-25565) · [Earlier phase 22567](../../question_series/browse/circle_overlap.md#phase-22567) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0038255101887245 | 18 | Ordinary brier. N=180, baseline 0.04973655944, candidate 0.04591104925. |
| Ordinary midpoint, log loss | pass | 0.014988575962761 | 18 | Ordinary log. N=180, baseline 0.1619385435, candidate 0.1469499676. |
| Sphere midpoint, Brier loss | pass | 0.003082740674184 | 18 | Sphere brier. N=180, baseline 0.05084318505, candidate 0.04776044437. |
| Sphere midpoint, log loss | pass | 0.012611487106373 | 18 | Sphere log. N=180, baseline 0.1651541294, candidate 0.1525426423. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a single direction acceptable to every record · [four or more marked directions] with [a neighboring pair 30° apart] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=180, baseline 0.04973655944, candidate 0.04591104925. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an equally spaced triple]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=180, baseline 0.1651541294, candidate 0.1525426423. Score 0.012611487106373. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25568

Conflicting circular answers · a conflict repairable by deleting one direction · [four or more marked directions] with [a neighboring pair 30° apart] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22568](../../question_series/browse/circle_enrichment.md#phase-22568) · [Earlier phase 22568](../../question_series/browse/circle_enrichment.md#phase-22568) (mixed) · Follow [25569](#phase-25569) / [25570](#phase-25570)

**Conclusion** · Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 2 | Cross-fitted calibration. Scored 162 cases, minimum required support 2. |
| Evaluation Brier loss | insufficient | — | 0 | Evaluation. Scored 189 cases, minimum required support 0. |
| Evaluation squared angular loss | insufficient | — | 0 | Evaluation angular loss. Scored 189 cases, minimum required support 0. |
| Weakest evaluation block, Brier loss | insufficient | — | 0 | Four block gains unscored, 0.009176275, 0.01313159, unscored. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · [four or more marked directions] with [a neighboring pair 30° apart] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. Scored 162 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [an antipodal pair]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Insufficient. Four block gains unscored, 0.009176275, 0.01313159, unscored. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25569 and 25570. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25569

Conflicting circular answers · a conflict repairable by deleting one direction · [four or more marked directions] with [a neighboring pair 30° apart] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25568](#phase-25568) · [Earlier phase 22569](../../question_series/browse/circle_compression.md#phase-22569) (incomplete) · Follow [25571](#phase-25571)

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
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · [four or more marked directions] with [a neighboring pair 30° apart] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Calibration rate difference, Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. A calibration clue level is absent; the direction is unknown. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction +0. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Insufficient. A calibration clue level is absent; the direction is unknown. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 25571. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25570

Conflicting circular answers · a conflict repairable by deleting one direction · [four or more marked directions] with [a neighboring pair 30° apart] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25568](#phase-25568) · [Earlier phase 22570](../../question_series/browse/circle_sphere.md#phase-22570) (mixed) · Follow [25572](#phase-25572)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.35271317829457 | 28 | Clue absent 14/28, present 19/129; direction -1. |
| Evaluation rate difference | pass | 0.35030828956383 | 29 | Clue absent 14/29, present 20/151; direction -1. |
| Matched evaluation difference | pass | 0.14092432950192 | 102 | Matched 102/180 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.31582553094314 | 29 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · [four or more marked directions] with [a neighboring pair 30° apart] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 14/28, present 19/129; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [an antipodal pair], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.31582553094314. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25572. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25571

Conflicting circular answers · a conflict repairable by deleting one direction · [four or more marked directions] with [a neighboring pair 30° apart] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25569](#phase-25569) · [Earlier phase 22571](../../question_series/browse/circle_erasure.md#phase-22571) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 9 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 9 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 9 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 9 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · [four or more marked directions] with [a neighboring pair 30° apart] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 9 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [an equally spaced triple]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 9 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 25572

Conflicting circular answers · a conflict repairable by deleting one direction · [four or more marked directions] with [a neighboring pair 30° apart] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25570](#phase-25570) · [Earlier phase 22572](../../question_series/browse/circle_overlap.md#phase-22572) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0091393671951399 | 18 | Ordinary brier. N=180, baseline 0.1411908198, candidate 0.1320514526. |
| Ordinary midpoint, log loss | pass | 0.031402194063017 | 18 | Ordinary log. N=180, baseline 0.45223837, candidate 0.4208361759. |
| Sphere midpoint, Brier loss | pass | 0.010165705384672 | 18 | Sphere brier. N=180, baseline 0.1414028543, candidate 0.1312371489. |
| Sphere midpoint, log loss | pass | 0.035910436370087 | 18 | Sphere log. N=180, baseline 0.4526027571, candidate 0.4166923207. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Nonempty sets of directions, with rotations grouped in the finite circle model. |
| **What** | What specific proposition does this phase test? | Conflicting circular answers · a conflict repairable by deleting one direction · [four or more marked directions] with [a neighboring pair 30° apart] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The circular direction sets at ±60°. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=180, baseline 0.1411908198, candidate 0.1320514526. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [an equally spaced triple]. Third clue [an antipodal pair]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=180, baseline 0.4526027571, candidate 0.4166923207. Score 0.035910436370087. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
