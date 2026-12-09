# Questions across all future actions · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25573

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [second action having a fixed point]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22573](../../question_series/browse/machine_enrichment.md#phase-22573) · [Earlier phase 22573](../../question_series/browse/machine_enrichment.md#phase-22573) (mixed) · Follow [25574](#phase-25574) / [25575](#phase-25575)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.24872665288527 | 229 | Cross-fitted calibration. N=1656, baseline 0.2487293285, candidate 2.67558653e-06. |
| Evaluation Brier loss | pass | 0.24637879529262 | 324 | Evaluation. N=1674, baseline 0.2463802855, candidate 1.490180679e-06. |
| Evaluation squared angular loss | pass | 0.60804482099194 | 324 | Evaluation angular loss. N=1674, baseline 0.6092515638, candidate 0.001206742827. |
| Weakest evaluation block, Brier loss | pass | 0.24468408915541 | 324 | Four block gains 0.2446841, 0.2467678, 0.2457057, 0.2482919. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [second action having a fixed point]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2487293285, candidate 2.67558653e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.2446841, 0.2467678, 0.2457057, 0.2482919. Score 0.24468408915541. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25574 and 25575. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25574

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [second action having a fixed point]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25573](#phase-25573) · [Earlier phase 22574](../../question_series/browse/machine_compression.md#phase-22574) (incomplete) · Follow [25576](#phase-25576)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 410 | Clue absent 496/496, present 0/410; direction -1. |
| Evaluation rate difference | pass | 1 | 391 | Clue absent 512/512, present 0/391; direction -1. |
| Matched evaluation difference | pass | 1 | 903 | Matched 903/903 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99744245524297 | 391 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [second action having a fixed point]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 496/496, present 0/410; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99744245524297. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25576. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25575

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [second action having a fixed point]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25573](#phase-25573) · [Earlier phase 22575](../../question_series/browse/machine_sphere.md#phase-22575) (mixed) · Follow [25577](#phase-25577)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 324 | Clue absent 426/426, present 0/324; direction -1. |
| Evaluation rate difference | pass | 1 | 342 | Clue absent 429/429, present 0/342; direction -1. |
| Matched evaluation difference | pass | 1 | 771 | Matched 771/771 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99707602339181 | 342 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [second action having a fixed point]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 426/426, present 0/324; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99707602339181. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25577. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25576

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [second action having a fixed point]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25574](#phase-25574) · [Earlier phase 22576](../../question_series/browse/machine_erasure.md#phase-22576) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00023757690826101 | 81 | Ordinary brier. N=903, baseline 0.06174729319, candidate 0.0619848701. |
| Ordinary midpoint, log loss | fail | -0.00062732637810348 | 81 | Ordinary log. N=903, baseline 0.2846767842, candidate 0.2853041105. |
| Sphere midpoint, Brier loss | fail | -0.0013088169099761 | 81 | Sphere brier. N=903, baseline 0.02478431883, candidate 0.02609313574. |
| Sphere midpoint, log loss | fail | -0.004713286385182 | 81 | Sphere log. N=903, baseline 0.1703310537, candidate 0.1750443401. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [second action having a fixed point]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=903, baseline 0.06174729319, candidate 0.0619848701. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one state permitting either reply]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=903, baseline 0.1703310537, candidate 0.1750443401. Score -0.004713286385182. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25577

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [second action having a fixed point]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25575](#phase-25575) · [Earlier phase 22577](../../question_series/browse/machine_overlap.md#phase-22577) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00032897610474256 | 62 | Ordinary brier. N=771, baseline 0.06207218583, candidate 0.06240116193. |
| Ordinary midpoint, log loss | fail | -0.00087198290374968 | 62 | Ordinary log. N=771, baseline 0.284488317, candidate 0.2853602999. |
| Sphere midpoint, Brier loss | fail | -0.0016237053491451 | 62 | Sphere brier. N=771, baseline 0.02549727955, candidate 0.0271209849. |
| Sphere midpoint, log loss | fail | -0.0057559043706055 | 62 | Sphere log. N=771, baseline 0.1719671297, candidate 0.1777230341. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [second action having a fixed point]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=771, baseline 0.06207218583, candidate 0.06240116193. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one state permitting either reply]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=771, baseline 0.1719671297, candidate 0.1777230341. Score -0.0057559043706055. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25578

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [second action having a fixed point]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22578](../../question_series/browse/machine_enrichment.md#phase-22578) · [Earlier phase 22578](../../question_series/browse/machine_enrichment.md#phase-22578) (four_fail) · Follow [25579](#phase-25579) / [25580](#phase-25580)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.10828331116122 | 229 | Cross-fitted calibration. N=1656, baseline 0.2051845702, candidate 0.09690125907. |
| Evaluation Brier loss | pass | 0.099396882233871 | 324 | Evaluation. N=1674, baseline 0.2002815936, candidate 0.1008847114. |
| Evaluation squared angular loss | pass | 0.26203761510879 | 324 | Evaluation angular loss. N=1674, baseline 0.5106628974, candidate 0.2486252823. |
| Weakest evaluation block, Brier loss | pass | 0.091460998299361 | 324 | Four block gains 0.1073166, 0.09486377, 0.1042117, 0.091461. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [second action having a fixed point]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2051845702, candidate 0.09690125907. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.1073166, 0.09486377, 0.1042117, 0.091461. Score 0.091460998299361. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25579 and 25580. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25579

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [second action having a fixed point]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25578](#phase-25578) · [Earlier phase 22579](../../question_series/browse/machine_compression.md#phase-22579) (incomplete) · Follow [25581](#phase-25581)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.56585365853659 | 410 | Clue absent 0/496, present 232/410; direction +1. |
| Evaluation rate difference | pass | 0.58312020460358 | 391 | Clue absent 0/512, present 228/391; direction +1. |
| Matched evaluation difference | pass | 0.53484382762047 | 903 | Matched 903/903 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.58056265984655 | 391 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [second action having a fixed point]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/496, present 232/410; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.58056265984655. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25581. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25580

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [second action having a fixed point]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25578](#phase-25578) · [Earlier phase 22580](../../question_series/browse/machine_sphere.md#phase-22580) (mixed) · Follow [25582](#phase-25582)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.75925925925926 | 324 | Clue absent 0/426, present 246/324; direction +1. |
| Evaluation rate difference | pass | 0.69590643274854 | 342 | Clue absent 0/429, present 238/342; direction +1. |
| Matched evaluation difference | pass | 0.68726708074534 | 771 | Matched 771/771 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.69298245614035 | 342 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [second action having a fixed point]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/426, present 246/324; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.69298245614035. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25582. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25581

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [second action having a fixed point]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25579](#phase-25579) · [Earlier phase 22581](../../question_series/browse/machine_erasure.md#phase-22581) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0027061909475848 | 86 | Ordinary brier. N=903, baseline 0.1274716673, candidate 0.1247654764. |
| Ordinary midpoint, log loss | pass | 0.0050332422869776 | 86 | Ordinary log. N=903, baseline 0.3981469753, candidate 0.393113733. |
| Sphere midpoint, Brier loss | pass | 0.0026390690608289 | 86 | Sphere brier. N=903, baseline 0.1221726255, candidate 0.1195335564. |
| Sphere midpoint, log loss | pass | 0.0038528936275298 | 86 | Sphere log. N=903, baseline 0.3670144838, candidate 0.3631615902. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [second action having a fixed point]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=903, baseline 0.1274716673, candidate 0.1247654764. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=903, baseline 0.3670144838, candidate 0.3631615902. Score 0.0038528936275298. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25582

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [second action having a fixed point]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25580](#phase-25580) · [Earlier phase 22582](../../question_series/browse/machine_overlap.md#phase-22582) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0031572415358865 | 53 | Ordinary brier. N=771, baseline 0.1192884281, candidate 0.1161311866. |
| Ordinary midpoint, log loss | pass | 0.0061819965908996 | 53 | Ordinary log. N=771, baseline 0.3941702035, candidate 0.3879882069. |
| Sphere midpoint, Brier loss | pass | 0.003281883696908 | 53 | Sphere brier. N=771, baseline 0.1091559915, candidate 0.1058741078. |
| Sphere midpoint, log loss | pass | 0.0052646803615341 | 53 | Sphere log. N=771, baseline 0.3515348639, candidate 0.3462701836. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [second action having a fixed point]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=771, baseline 0.1192884281, candidate 0.1161311866. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=771, baseline 0.3515348639, candidate 0.3462701836. Score 0.0052646803615341. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25583

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22583](../../question_series/browse/machine_enrichment.md#phase-22583) · [Earlier phase 22583](../../question_series/browse/machine_enrichment.md#phase-22583) (mixed) · Follow [25584](#phase-25584) / [25585](#phase-25585)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.2471502686803 | 63 | Cross-fitted calibration. N=1656, baseline 0.2471559648, candidate 5.696104797e-06. |
| Evaluation Brier loss | pass | 0.24686954782912 | 91 | Evaluation. N=1674, baseline 0.2468729029, candidate 3.355109807e-06. |
| Evaluation squared angular loss | pass | 0.60872171834696 | 91 | Evaluation angular loss. N=1674, baseline 0.6099491016, candidate 0.001227383294. |
| Weakest evaluation block, Brier loss | pass | 0.24584624399694 | 91 | Four block gains 0.2459637, 0.2483835, 0.2458462, 0.247271. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2471559648, candidate 5.696104797e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.2459637, 0.2483835, 0.2458462, 0.247271. Score 0.24584624399694. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25584 and 25585. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25584

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25583](#phase-25583) · [Earlier phase 22584](../../question_series/browse/machine_compression.md#phase-22584) (four_pass) · Follow [25586](#phase-25586)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 91 | Clue absent 135/135, present 0/91; direction -1. |
| Evaluation rate difference | pass | 1 | 110 | Clue absent 123/123, present 0/110; direction -1. |
| Matched evaluation difference | pass | 1 | 223 | Matched 223/233 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99090909090909 | 110 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 135/135, present 0/91; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99090909090909. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25586. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25585

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25583](#phase-25583) · [Earlier phase 22585](../../question_series/browse/machine_sphere.md#phase-22585) (mixed) · Follow [25587](#phase-25587)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 643 | Clue absent 787/787, present 0/643; direction -1. |
| Evaluation rate difference | pass | 1 | 623 | Clue absent 818/818, present 0/623; direction -1. |
| Matched evaluation difference | pass | 1 | 1441 | Matched 1441/1441 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.9983948635634 | 623 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 787/787, present 0/643; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.9983948635634. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25587. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25586

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25584](#phase-25584) · [Earlier phase 22586](../../question_series/browse/machine_erasure.md#phase-22586) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0010534459036659 | 22 | Ordinary brier. N=233, baseline 0.06465855451, candidate 0.06571200041. |
| Ordinary midpoint, log loss | fail | -0.0026950344528154 | 22 | Ordinary log. N=233, baseline 0.2892127594, candidate 0.2919077938. |
| Sphere midpoint, Brier loss | fail | -0.0033592939200988 | 22 | Sphere brier. N=233, baseline 0.03062821547, candidate 0.03398750939. |
| Sphere midpoint, log loss | fail | -0.010737975262805 | 22 | Sphere log. N=233, baseline 0.1881604252, candidate 0.1988984004. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=233, baseline 0.06465855451, candidate 0.06571200041. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one state permitting either reply]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=233, baseline 0.1881604252, candidate 0.1988984004. Score -0.010737975262805. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25587

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25585](#phase-25585) · [Earlier phase 22587](../../question_series/browse/machine_overlap.md#phase-22587) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00016921654888304 | 207 | Ordinary brier. N=1441, baseline 0.06160418391, candidate 0.06177340046. |
| Ordinary midpoint, log loss | fail | -0.00045130341799032 | 207 | Ordinary log. N=1441, baseline 0.2841681137, candidate 0.2846194171. |
| Sphere midpoint, Brier loss | fail | -0.001164859119336 | 207 | Sphere brier. N=1441, baseline 0.02402188193, candidate 0.02518674105. |
| Sphere midpoint, log loss | fail | -0.0043661521853929 | 207 | Sphere log. N=1441, baseline 0.1673258958, candidate 0.171692048. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1441, baseline 0.06160418391, candidate 0.06177340046. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1441, baseline 0.1673258958, candidate 0.171692048. Score -0.0043661521853929. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25588

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22588](../../question_series/browse/machine_enrichment.md#phase-22588) · [Earlier phase 22588](../../question_series/browse/machine_enrichment.md#phase-22588) (four_fail) · Follow [25589](#phase-25589) / [25590](#phase-25590)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.10652866649282 | 63 | Cross-fitted calibration. N=1656, baseline 0.2022004973, candidate 0.09567183084. |
| Evaluation Brier loss | pass | 0.10305165670601 | 91 | Evaluation. N=1674, baseline 0.2000671538, candidate 0.09701549709. |
| Evaluation squared angular loss | pass | 0.26660727227753 | 91 | Evaluation angular loss. N=1674, baseline 0.5083938159, candidate 0.2417865436. |
| Weakest evaluation block, Brier loss | pass | 0.095002797576571 | 91 | Four block gains 0.1153292, 0.09886081, 0.1034187, 0.0950028. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2022004973, candidate 0.09567183084. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.1153292, 0.09886081, 0.1034187, 0.0950028. Score 0.095002797576571. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25589 and 25590. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25589

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25588](#phase-25588) · [Earlier phase 22589](../../question_series/browse/machine_compression.md#phase-22589) (four_fail) · Follow [25591](#phase-25591)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.34065934065934 | 91 | Clue absent 0/135, present 31/91; direction +1. |
| Evaluation rate difference | pass | 0.39090909090909 | 110 | Clue absent 0/123, present 43/110; direction +1. |
| Matched evaluation difference | pass | 0.36710858585859 | 223 | Matched 223/233 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.38181818181818 | 110 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/135, present 31/91; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.38181818181818. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25591. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25590

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25588](#phase-25588) · [Earlier phase 22590](../../question_series/browse/machine_sphere.md#phase-22590) (four_pass) · Follow [25592](#phase-25592)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.69517884914463 | 643 | Clue absent 0/787, present 447/643; direction +1. |
| Evaluation rate difference | pass | 0.67897271268058 | 623 | Clue absent 0/818, present 423/623; direction +1. |
| Matched evaluation difference | pass | 0.65759211056241 | 1441 | Matched 1441/1441 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.67736757624398 | 623 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/787, present 447/643; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.67736757624398. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25592. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25591

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25589](#phase-25589) · [Earlier phase 22591](../../question_series/browse/machine_erasure.md#phase-22591) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0019825529741063 | 5 | Ordinary brier. N=233, baseline 0.125754226, candidate 0.127736779. |
| Ordinary midpoint, log loss | fail | -0.0059219421734298 | 5 | Ordinary log. N=233, baseline 0.381066885, candidate 0.3869888272. |
| Sphere midpoint, Brier loss | fail | -0.0017323676569999 | 5 | Sphere brier. N=233, baseline 0.1254465902, candidate 0.1271789579. |
| Sphere midpoint, log loss | fail | -0.0065033790243001 | 5 | Sphere log. N=233, baseline 0.3712803268, candidate 0.3777837059. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=233, baseline 0.125754226, candidate 0.127736779. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=233, baseline 0.3712803268, candidate 0.3777837059. Score -0.0065033790243001. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25592

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25590](#phase-25590) · [Earlier phase 22592](../../question_series/browse/machine_overlap.md#phase-22592) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00058637016424516 | 121 | Ordinary brier. N=1441, baseline 0.1214379575, candidate 0.1208515873. |
| Ordinary midpoint, log loss | pass | 0.0010921495660607 | 121 | Ordinary log. N=1441, baseline 0.3952436362, candidate 0.3941514866. |
| Sphere midpoint, Brier loss | pass | 0.00052357160082356 | 121 | Sphere brier. N=1441, baseline 0.1123302109, candidate 0.1118066393. |
| Sphere midpoint, log loss | pass | 0.00023964021169159 | 121 | Sphere log. N=1441, baseline 0.3536169409, candidate 0.3533773007. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1441, baseline 0.1214379575, candidate 0.1208515873. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one state permitting either reply]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1441, baseline 0.3536169409, candidate 0.3533773007. Score 0.00023964021169159. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25593

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22593](../../question_series/browse/machine_enrichment.md#phase-22593) · [Earlier phase 22593](../../question_series/browse/machine_enrichment.md#phase-22593) (mixed) · Follow [25594](#phase-25594) / [25595](#phase-25595)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.23095534785827 | 204 | Cross-fitted calibration. N=1656, baseline 0.2309581821, candidate 2.834217255e-06. |
| Evaluation Brier loss | pass | 0.22559879553704 | 291 | Evaluation. N=1674, baseline 0.2256003459, candidate 1.550365309e-06. |
| Evaluation squared angular loss | pass | 0.56537575409844 | 291 | Evaluation angular loss. N=1674, baseline 0.566569929, candidate 0.001194174881. |
| Weakest evaluation block, Brier loss | pass | 0.21727341496943 | 291 | Four block gains 0.2291921, 0.2319896, 0.2172734, 0.2241402. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2309581821, candidate 2.834217255e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.2291921, 0.2319896, 0.2172734, 0.2241402. Score 0.21727341496943. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25594 and 25595. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25594

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25593](#phase-25593) · [Earlier phase 22594](../../question_series/browse/machine_compression.md#phase-22594) (incomplete) · Follow [25596](#phase-25596)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 291 | Clue absent 607/607, present 0/291; direction -1. |
| Evaluation rate difference | pass | 1 | 276 | Clue absent 629/629, present 0/276; direction -1. |
| Matched evaluation difference | pass | 1 | 905 | Matched 905/905 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.9963768115942 | 276 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 607/607, present 0/291; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.9963768115942. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25596. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25595

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25593](#phase-25593) · [Earlier phase 22595](../../question_series/browse/machine_sphere.md#phase-22595) (four_pass) · Follow [25597](#phase-25597)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 315 | Clue absent 315/315, present 0/443; direction -1. |
| Evaluation rate difference | pass | 1 | 312 | Clue absent 312/312, present 0/457; direction -1. |
| Matched evaluation difference | pass | 1 | 769 | Matched 769/769 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99679487179487 | 312 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 315/315, present 0/443; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99679487179487. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25597. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25596

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25594](#phase-25594) · [Earlier phase 22596](../../question_series/browse/machine_erasure.md#phase-22596) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00027572572134495 | 81 | Ordinary brier. N=905, baseline 0.05335340443, candidate 0.05362913015. |
| Ordinary midpoint, log loss | fail | -0.00073831004608674 | 81 | Ordinary log. N=905, baseline 0.2494169071, candidate 0.2501552171. |
| Sphere midpoint, Brier loss | fail | -0.0014616358801644 | 81 | Sphere brier. N=905, baseline 0.02307284492, candidate 0.0245344808. |
| Sphere midpoint, log loss | fail | -0.0052450186385912 | 81 | Sphere log. N=905, baseline 0.1518726275, candidate 0.1571176461. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=905, baseline 0.05335340443, candidate 0.05362913015. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=905, baseline 0.1518726275, candidate 0.1571176461. Score -0.0052450186385912. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25597

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25595](#phase-25595) · [Earlier phase 22597](../../question_series/browse/machine_overlap.md#phase-22597) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00033341086263694 | 88 | Ordinary brier. N=769, baseline 0.06062977781, candidate 0.06096318868. |
| Ordinary midpoint, log loss | fail | -0.00088827399608526 | 88 | Ordinary log. N=769, baseline 0.2795301151, candidate 0.2804183891. |
| Sphere midpoint, Brier loss | fail | -0.001674283508573 | 88 | Sphere brier. N=769, baseline 0.02499036825, candidate 0.02666465175. |
| Sphere midpoint, log loss | fail | -0.0060843880638897 | 88 | Sphere log. N=769, baseline 0.1690069467, candidate 0.1750913347. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=769, baseline 0.06062977781, candidate 0.06096318868. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=769, baseline 0.1690069467, candidate 0.1750913347. Score -0.0060843880638897. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25598

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22598](../../question_series/browse/machine_enrichment.md#phase-22598) · [Earlier phase 22598](../../question_series/browse/machine_enrichment.md#phase-22598) (four_fail) · Follow [25599](#phase-25599) / [25600](#phase-25600)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.093230692149143 | 204 | Cross-fitted calibration. N=1656, baseline 0.1920291911, candidate 0.09879849898. |
| Evaluation Brier loss | pass | 0.086711312019425 | 291 | Evaluation. N=1674, baseline 0.1858252018, candidate 0.0991138898. |
| Evaluation squared angular loss | pass | 0.23043513180469 | 291 | Evaluation angular loss. N=1674, baseline 0.477293148, candidate 0.2468580162. |
| Weakest evaluation block, Brier loss | pass | 0.079312355942343 | 291 | Four block gains 0.09828306, 0.08611282, 0.08355652, 0.07931236. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1920291911, candidate 0.09879849898. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.09828306, 0.08611282, 0.08355652, 0.07931236. Score 0.079312355942343. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25599 and 25600. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25599

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25598](#phase-25598) · [Earlier phase 22599](../../question_series/browse/machine_compression.md#phase-22599) (incomplete) · Follow [25601](#phase-25601)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.56013745704467 | 291 | Clue absent 0/607, present 163/291; direction +1. |
| Evaluation rate difference | pass | 0.53985507246377 | 276 | Clue absent 0/629, present 149/276; direction +1. |
| Matched evaluation difference | pass | 0.53985507246377 | 905 | Matched 905/905 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.53623188405797 | 276 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/607, present 163/291; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.53623188405797. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25601. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25600

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25598](#phase-25598) · [Earlier phase 22600](../../question_series/browse/machine_sphere.md#phase-22600) (four_pass) · Follow [25602](#phase-25602)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.71106094808126 | 315 | Clue absent 0/315, present 315/443; direction +1. |
| Evaluation rate difference | pass | 0.69365426695842 | 312 | Clue absent 0/312, present 317/457; direction +1. |
| Matched evaluation difference | pass | 0.6811964857508 | 769 | Matched 769/769 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.6904491387533 | 312 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/315, present 315/443; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.6904491387533. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25602. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25601

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25599](#phase-25599) · [Earlier phase 22601](../../question_series/browse/machine_erasure.md#phase-22601) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0017138133150612 | 46 | Ordinary brier. N=905, baseline 0.09026365806, candidate 0.08854984475. |
| Ordinary midpoint, log loss | pass | 0.0033502811495574 | 46 | Ordinary log. N=905, baseline 0.2949102748, candidate 0.2915599936. |
| Sphere midpoint, Brier loss | pass | 0.0015878609186384 | 46 | Sphere brier. N=905, baseline 0.08770433482, candidate 0.0861164739. |
| Sphere midpoint, log loss | pass | 0.0021111966394213 | 46 | Sphere log. N=905, baseline 0.2695605822, candidate 0.2674493855. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=905, baseline 0.09026365806, candidate 0.08854984475. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=905, baseline 0.2695605822, candidate 0.2674493855. Score 0.0021111966394213. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25602

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25600](#phase-25600) · [Earlier phase 22602](../../question_series/browse/machine_overlap.md#phase-22602) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0080498195367461 | 92 | Ordinary brier. N=769, baseline 0.1540668196, candidate 0.1460170001. |
| Ordinary midpoint, log loss | pass | 0.016249049730096 | 92 | Ordinary log. N=769, baseline 0.4824145273, candidate 0.4661654776. |
| Sphere midpoint, Brier loss | pass | 0.0082683942326405 | 92 | Sphere brier. N=769, baseline 0.1429020803, candidate 0.1346336861. |
| Sphere midpoint, log loss | pass | 0.015670816961255 | 92 | Sphere log. N=769, baseline 0.4434769224, candidate 0.4278061055. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=769, baseline 0.1540668196, candidate 0.1460170001. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=769, baseline 0.4434769224, candidate 0.4278061055. Score 0.015670816961255. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25603

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22603](../../question_series/browse/machine_enrichment.md#phase-22603) · [Earlier phase 22603](../../question_series/browse/machine_enrichment.md#phase-22603) (four_fail) · Follow [25604](#phase-25604) / [25605](#phase-25605)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.007786810933238 | 163 | Cross-fitted calibration. N=1656, baseline 0.08354872526, candidate 0.07576191432. |
| Evaluation Brier loss | pass | 0.010514259374589 | 226 | Evaluation. N=1674, baseline 0.08515755642, candidate 0.07464329705. |
| Evaluation squared angular loss | pass | 0.028510015295103 | 226 | Evaluation angular loss. N=1674, baseline 0.2272439038, candidate 0.1987338885. |
| Weakest evaluation block, Brier loss | pass | 0.0009982482463871 | 226 | Four block gains 0.01181746, 0.0009982482, 0.01533833, 0.01379926. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.08354872526, candidate 0.07576191432. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one state permitting either reply]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01181746, 0.0009982482, 0.01533833, 0.01379926. Score 0.0009982482463871. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25604 and 25605. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25604

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25603](#phase-25603) · [Earlier phase 22604](../../question_series/browse/machine_compression.md#phase-22604) (four_fail) · Follow [25606](#phase-25606)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0 | 281 | Clue absent 0/281, present 0/291; direction +1. |
| Evaluation rate difference | fail | 0 | 276 | Clue absent 0/289, present 0/276; direction +1. |
| Matched evaluation difference | fail | 0 | 565 | Matched 565/565 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0034602076124567 | 276 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 0/281, present 0/291; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0034602076124567. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25606. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25605

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25603](#phase-25603) · [Earlier phase 22605](../../question_series/browse/machine_sphere.md#phase-22605) (four_pass) · Follow [25607](#phase-25607)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.27518204509355 | 226 | Clue absent 143/226, present 779/858; direction +1. |
| Evaluation rate difference | pass | 0.33369086908691 | 200 | Clue absent 115/200, present 826/909; direction +1. |
| Matched evaluation difference | pass | 0.33260051712993 | 1109 | Matched 1109/1109 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.32869086908691 | 200 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 143/226, present 779/858; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.32869086908691. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25607. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25606

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25604](#phase-25604) · [Earlier phase 22606](../../question_series/browse/machine_erasure.md#phase-22606) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -2.392546559797e-07 | 162 | Ordinary brier. N=565, baseline 1.71107877e-06, candidate 1.950333426e-06. |
| Ordinary midpoint, log loss | fail | -2.1710499275667e-05 | 162 | Ordinary log. N=565, baseline 0.001308850343, candidate 0.001330560843. |
| Sphere midpoint, Brier loss | fail | -1.3146664834396e-07 | 162 | Sphere brier. N=565, baseline 1.614902948e-06, candidate 1.746369596e-06. |
| Sphere midpoint, log loss | fail | -2.6667937217113e-06 | 162 | Sphere log. N=565, baseline 0.001271530356, candidate 0.001274197149. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=565, baseline 1.71107877e-06, candidate 1.950333426e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [second action having a fixed point]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=565, baseline 0.001271530356, candidate 0.001274197149. Score -2.6667937217113e-06. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25607

Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25605](#phase-25605) · [Earlier phase 22607](../../question_series/browse/machine_overlap.md#phase-22607) (incomplete)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 8.8893772495949e-05 | 58 | Ordinary brier. N=1109, baseline 0.1177911865, candidate 0.1177022927. |
| Ordinary midpoint, log loss | pass | 0.00032964685320103 | 58 | Ordinary log. N=1109, baseline 0.3888164549, candidate 0.3884868081. |
| Sphere midpoint, Brier loss | pass | 0.00010202192095529 | 58 | Sphere brier. N=1109, baseline 0.118212453, candidate 0.1181104311. |
| Sphere midpoint, log loss | pass | 0.00039558847453469 | 58 | Sphere log. N=1109, baseline 0.3897785228, candidate 0.3893829344. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1109, baseline 0.1177911865, candidate 0.1177022927. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1109, baseline 0.3897785228, candidate 0.3893829344. Score 0.00039558847453469. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25608

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22608](../../question_series/browse/machine_enrichment.md#phase-22608) · [Earlier phase 22608](../../question_series/browse/machine_enrichment.md#phase-22608) (four_pass) · Follow [25609](#phase-25609) / [25610](#phase-25610)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0057705311598696 | 163 | Cross-fitted calibration. N=1656, baseline 0.1541294672, candidate 0.148358936. |
| Evaluation Brier loss | pass | 0.0067982573386211 | 226 | Evaluation. N=1674, baseline 0.1476711687, candidate 0.1408729113. |
| Evaluation squared angular loss | pass | 0.02141848116292 | 226 | Evaluation angular loss. N=1674, baseline 0.3871042748, candidate 0.3656857936. |
| Weakest evaluation block, Brier loss | pass | 0.00093264333684095 | 226 | Four block gains 0.006931968, 0.0009326433, 0.008677585, 0.01054989. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1541294672, candidate 0.148358936. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one state permitting either reply]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.006931968, 0.0009326433, 0.008677585, 0.01054989. Score 0.00093264333684095. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25609 and 25610. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25609

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25608](#phase-25608) · [Earlier phase 22609](../../question_series/browse/machine_compression.md#phase-22609) (four_fail) · Follow [25611](#phase-25611)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.08399065683433 | 281 | Clue absent 181/281, present 163/291; direction -1. |
| Evaluation rate difference | pass | 0.12104458151547 | 276 | Clue absent 191/289, present 149/276; direction -1. |
| Matched evaluation difference | pass | 0.12157383525565 | 565 | Matched 565/565 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.11742139310967 | 276 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 181/281, present 163/291; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.11742139310967. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 25611. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 25610

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25608](#phase-25608) · [Earlier phase 22610](../../question_series/browse/machine_sphere.md#phase-22610) (four_pass) · Follow [25612](#phase-25612)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23514243868226 | 226 | Clue absent 70/226, present 64/858; direction -1. |
| Evaluation rate difference | pass | 0.23959295929593 | 200 | Clue absent 62/200, present 64/909; direction -1. |
| Matched evaluation difference | pass | 0.24184356819651 | 1109 | Matched 1109/1109 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.23459295929593 | 200 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 70/226, present 64/858; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.23459295929593. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25612. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25611

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25609](#phase-25609) · [Earlier phase 22611](../../question_series/browse/machine_erasure.md#phase-22611) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0067974473501625 | 91 | Ordinary brier. N=565, baseline 0.2375493225, candidate 0.2307518751. |
| Ordinary midpoint, log loss | pass | 0.013784447729962 | 91 | Ordinary log. N=565, baseline 0.6679176637, candidate 0.654133216. |
| Sphere midpoint, Brier loss | pass | 0.0068339451194827 | 91 | Sphere brier. N=565, baseline 0.2375475271, candidate 0.2307135819. |
| Sphere midpoint, log loss | pass | 0.01385816519639 | 91 | Sphere log. N=565, baseline 0.6679136348, candidate 0.6540554696. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=565, baseline 0.2375493225, candidate 0.2307518751. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=565, baseline 0.6679136348, candidate 0.6540554696. Score 0.01385816519639. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25612

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25610](#phase-25610) · [Earlier phase 22612](../../question_series/browse/machine_overlap.md#phase-22612) (four_pass)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00014250154257503 | 58 | Ordinary brier. N=1109, baseline 0.09446754729, candidate 0.09432504575. |
| Ordinary midpoint, log loss | pass | 0.00033751572774748 | 58 | Ordinary log. N=1109, baseline 0.3288637081, candidate 0.3285261923. |
| Sphere midpoint, Brier loss | pass | 0.00011945019595411 | 58 | Sphere brier. N=1109, baseline 0.09467382508, candidate 0.09455437488. |
| Sphere midpoint, log loss | pass | 0.00027075338123744 | 58 | Sphere log. N=1109, baseline 0.3293116151, candidate 0.3290408617. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1109, baseline 0.09446754729, candidate 0.09432504575. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1109, baseline 0.3293116151, candidate 0.3290408617. Score 0.00027075338123744. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25613

Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22613](../../question_series/browse/machine_enrichment.md#phase-22613) · [Earlier phase 22613](../../question_series/browse/machine_enrichment.md#phase-22613) (mixed) · Follow [25614](#phase-25614) / [25615](#phase-25615)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.24701606018476 | 80 | Cross-fitted calibration. N=1656, baseline 0.2470207296, candidate 4.669417147e-06. |
| Evaluation Brier loss | pass | 0.24680084323534 | 117 | Evaluation. N=1674, baseline 0.2468033754, candidate 2.532205441e-06. |
| Evaluation squared angular loss | pass | 0.60863393493137 | 117 | Evaluation angular loss. N=1674, baseline 0.609820099, candidate 0.001186164054. |
| Weakest evaluation block, Brier loss | pass | 0.24562732772889 | 117 | Four block gains 0.2456273, 0.2471764, 0.2470848, 0.2472785. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2470207296, candidate 4.669417147e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.2456273, 0.2471764, 0.2470848, 0.2472785. Score 0.24562732772889. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25614 and 25615. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25614

Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25613](#phase-25613) · [Earlier phase 22614](../../question_series/browse/machine_compression.md#phase-22614) (four_pass) · Follow [25616](#phase-25616)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 117 | Clue absent 175/175, present 0/117; direction -1. |
| Evaluation rate difference | pass | 1 | 126 | Clue absent 152/152, present 0/126; direction -1. |
| Matched evaluation difference | pass | 1 | 278 | Matched 278/278 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99206349206349 | 126 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 175/175, present 0/117; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99206349206349. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25616. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25615

Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25613](#phase-25613) · [Earlier phase 22615](../../question_series/browse/machine_sphere.md#phase-22615) (mixed) · Follow [25617](#phase-25617)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 617 | Clue absent 747/747, present 0/617; direction -1. |
| Evaluation rate difference | pass | 1 | 607 | Clue absent 789/789, present 0/607; direction -1. |
| Matched evaluation difference | pass | 1 | 1396 | Matched 1396/1396 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99835255354201 | 607 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 747/747, present 0/617; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99835255354201. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25617. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25616

Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25614](#phase-25614) · [Earlier phase 22616](../../question_series/browse/machine_erasure.md#phase-22616) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00089630358110844 | 31 | Ordinary brier. N=278, baseline 0.0635246374, candidate 0.06442094098. |
| Ordinary midpoint, log loss | fail | -0.0023439184337165 | 31 | Ordinary log. N=278, baseline 0.2860287807, candidate 0.2883726992. |
| Sphere midpoint, Brier loss | fail | -0.0030372952737583 | 31 | Sphere brier. N=278, baseline 0.02914686334, candidate 0.03218415862. |
| Sphere midpoint, log loss | fail | -0.010271066132385 | 31 | Sphere log. N=278, baseline 0.1828276769, candidate 0.193098743. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=278, baseline 0.0635246374, candidate 0.06442094098. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=278, baseline 0.1828276769, candidate 0.193098743. Score -0.010271066132385. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25617

Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25615](#phase-25615) · [Earlier phase 22617](../../question_series/browse/machine_overlap.md#phase-22617) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00016319668896181 | 117 | Ordinary brier. N=1396, baseline 0.06169675235, candidate 0.06185994904. |
| Ordinary midpoint, log loss | fail | -0.00043232143238009 | 117 | Ordinary log. N=1396, baseline 0.2845324841, candidate 0.2849648056. |
| Sphere midpoint, Brier loss | fail | -0.0010625873767028 | 117 | Sphere brier. N=1396, baseline 0.0241100273, candidate 0.02517261468. |
| Sphere midpoint, log loss | fail | -0.0038869492981072 | 117 | Sphere log. N=1396, baseline 0.167773774, candidate 0.1716607233. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · both [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1396, baseline 0.06169675235, candidate 0.06185994904. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one state permitting either reply]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1396, baseline 0.167773774, candidate 0.1716607233. Score -0.0038869492981072. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25618

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22618](../../question_series/browse/machine_enrichment.md#phase-22618) · [Earlier phase 22618](../../question_series/browse/machine_enrichment.md#phase-22618) (four_fail) · Follow [25619](#phase-25619) / [25620](#phase-25620)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.10654980922057 | 80 | Cross-fitted calibration. N=1656, baseline 0.2019273053, candidate 0.09537749609. |
| Evaluation Brier loss | pass | 0.10303099678396 | 117 | Evaluation. N=1674, baseline 0.1993203655, candidate 0.09628936872. |
| Evaluation squared angular loss | pass | 0.26677559838966 | 117 | Evaluation angular loss. N=1674, baseline 0.5076255273, candidate 0.2408499289. |
| Weakest evaluation block, Brier loss | pass | 0.094462310338115 | 117 | Four block gains 0.112997, 0.09809253, 0.1069019, 0.09446231. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2019273053, candidate 0.09537749609. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.112997, 0.09809253, 0.1069019, 0.09446231. Score 0.094462310338115. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25619 and 25620. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25619

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25618](#phase-25618) · [Earlier phase 22619](../../question_series/browse/machine_compression.md#phase-22619) (mixed) · Follow [25621](#phase-25621)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.39316239316239 | 117 | Clue absent 0/175, present 46/117; direction +1. |
| Evaluation rate difference | pass | 0.3968253968254 | 126 | Clue absent 0/152, present 50/126; direction +1. |
| Matched evaluation difference | pass | 0.37230691056911 | 278 | Matched 278/278 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.38888888888889 | 126 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/175, present 46/117; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.38888888888889. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25621. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25620

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25618](#phase-25618) · [Earlier phase 22620](../../question_series/browse/machine_sphere.md#phase-22620) (four_pass) · Follow [25622](#phase-25622)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.7001620745543 | 617 | Clue absent 0/747, present 432/617; direction +1. |
| Evaluation rate difference | pass | 0.68533772652389 | 607 | Clue absent 0/789, present 416/607; direction +1. |
| Matched evaluation difference | pass | 0.66127008735189 | 1396 | Matched 1396/1396 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.6836902800659 | 607 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/747, present 432/617; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.6836902800659. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25622. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25621

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25619](#phase-25619) · [Earlier phase 22621](../../question_series/browse/machine_erasure.md#phase-22621) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0030856925730574 | 31 | Ordinary brier. N=278, baseline 0.1186263468, candidate 0.1217120394. |
| Ordinary midpoint, log loss | fail | -0.008633197647139 | 31 | Ordinary log. N=278, baseline 0.3657743697, candidate 0.3744075674. |
| Sphere midpoint, Brier loss | fail | -0.0028426043719192 | 31 | Sphere brier. N=278, baseline 0.1175168776, candidate 0.120359482. |
| Sphere midpoint, log loss | fail | -0.0096413947942968 | 31 | Sphere log. N=278, baseline 0.3516791026, candidate 0.3613204974. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=278, baseline 0.1186263468, candidate 0.1217120394. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=278, baseline 0.3516791026, candidate 0.3613204974. Score -0.0096413947942968. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25622

Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25620](#phase-25620) · [Earlier phase 22622](../../question_series/browse/machine_overlap.md#phase-22622) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0028146288178727 | 131 | Ordinary brier. N=1396, baseline 0.1216340838, candidate 0.118819455. |
| Ordinary midpoint, log loss | pass | 0.0056572865355259 | 131 | Ordinary log. N=1396, baseline 0.3964683927, candidate 0.3908111061. |
| Sphere midpoint, Brier loss | pass | 0.0034311019809309 | 131 | Sphere brier. N=1396, baseline 0.1122929969, candidate 0.1088618949. |
| Sphere midpoint, log loss | pass | 0.0059445058197018 | 131 | Sphere log. N=1396, baseline 0.3544354762, candidate 0.3484909704. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · both [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1396, baseline 0.1216340838, candidate 0.118819455. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1396, baseline 0.3544354762, candidate 0.3484909704. Score 0.0059445058197018. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
