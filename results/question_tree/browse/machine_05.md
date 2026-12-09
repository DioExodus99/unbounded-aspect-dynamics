# Questions across all future actions · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 25773

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [second action having a fixed point]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22773](../../question_series/browse/machine_enrichment.md#phase-22773) · [Earlier phase 22773](../../question_series/browse/machine_enrichment.md#phase-22773) (mixed) · Follow [25774](#phase-25774) / [25775](#phase-25775)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.24827704096624 | 196 | Cross-fitted calibration. N=1656, baseline 0.2482798306, candidate 2.789640856e-06. |
| Evaluation Brier loss | pass | 0.24660420218835 | 274 | Evaluation. N=1674, baseline 0.246605771, candidate 1.568780487e-06. |
| Evaluation squared angular loss | pass | 0.60836256017264 | 274 | Evaluation angular loss. N=1674, baseline 0.6095720643, candidate 0.001209504118. |
| Weakest evaluation block, Brier loss | pass | 0.24547961506221 | 274 | Four block gains 0.2454796, 0.2467576, 0.245524, 0.2486038. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [second action having a fixed point]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2482798306, candidate 2.789640856e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.2454796, 0.2467576, 0.245524, 0.2486038. Score 0.24547961506221. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25774 and 25775. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25774

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [second action having a fixed point]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25773](#phase-25773) · [Earlier phase 22774](../../question_series/browse/machine_compression.md#phase-22774) (four_pass) · Follow [25776](#phase-25776)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 274 | Clue absent 368/368, present 0/274; direction -1. |
| Evaluation rate difference | pass | 1 | 296 | Clue absent 361/361, present 0/296; direction -1. |
| Matched evaluation difference | pass | 1 | 657 | Matched 657/657 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99662162162162 | 296 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [second action having a fixed point]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 368/368, present 0/274; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99662162162162. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25776. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25775

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [second action having a fixed point]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25773](#phase-25773) · [Earlier phase 22775](../../question_series/browse/machine_sphere.md#phase-22775) (mixed) · Follow [25777](#phase-25777)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 460 | Clue absent 554/554, present 0/460; direction -1. |
| Evaluation rate difference | pass | 1 | 437 | Clue absent 580/580, present 0/437; direction -1. |
| Matched evaluation difference | pass | 1 | 1017 | Matched 1017/1017 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99771167048055 | 437 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [second action having a fixed point]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 554/554, present 0/460; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99771167048055. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25777. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25776

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [second action having a fixed point]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25774](#phase-25774) · [Earlier phase 22776](../../question_series/browse/machine_erasure.md#phase-22776) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00040585626949976 | 49 | Ordinary brier. N=657, baseline 0.06242208598, candidate 0.06282794225. |
| Ordinary midpoint, log loss | fail | -0.0010779525952881 | 49 | Ordinary log. N=657, baseline 0.2850938315, candidate 0.2861717841. |
| Sphere midpoint, Brier loss | fail | -0.0018459623956553 | 49 | Sphere brier. N=657, baseline 0.02605293069, candidate 0.02789889309. |
| Sphere midpoint, log loss | fail | -0.0064800310030589 | 49 | Sphere log. N=657, baseline 0.1737003681, candidate 0.1801803991. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [second action having a fixed point]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=657, baseline 0.06242208598, candidate 0.06282794225. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one state permitting either reply]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=657, baseline 0.1737003681, candidate 0.1801803991. Score -0.0064800310030589. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25777

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [second action having a fixed point]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25775](#phase-25775) · [Earlier phase 22777](../../question_series/browse/machine_overlap.md#phase-22777) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00020942061271537 | 94 | Ordinary brier. N=1017, baseline 0.06165239642, candidate 0.06186181703. |
| Ordinary midpoint, log loss | fail | -0.00055315194552785 | 94 | Ordinary log. N=1017, baseline 0.2844698278, candidate 0.2850229797. |
| Sphere midpoint, Brier loss | fail | -0.0012181885125596 | 94 | Sphere brier. N=1017, baseline 0.02453724706, candidate 0.02575543558. |
| Sphere midpoint, log loss | fail | -0.0044121705723971 | 94 | Sphere log. N=1017, baseline 0.1694457417, candidate 0.1738579123. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [second action having a fixed point]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1017, baseline 0.06165239642, candidate 0.06186181703. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one state permitting either reply]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1017, baseline 0.1694457417, candidate 0.1738579123. Score -0.0044121705723971. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25778

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [second action having a fixed point]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22778](../../question_series/browse/machine_enrichment.md#phase-22778) · [Earlier phase 22778](../../question_series/browse/machine_enrichment.md#phase-22778) (four_pass) · Follow [25779](#phase-25779) / [25780](#phase-25780)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.10707993872419 | 196 | Cross-fitted calibration. N=1656, baseline 0.2056702142, candidate 0.09859027544. |
| Evaluation Brier loss | pass | 0.098775088836047 | 274 | Evaluation. N=1674, baseline 0.2005652972, candidate 0.1017902084. |
| Evaluation squared angular loss | pass | 0.26039707722185 | 274 | Evaluation angular loss. N=1674, baseline 0.5115674501, candidate 0.2511703729. |
| Weakest evaluation block, Brier loss | pass | 0.091264134826269 | 274 | Four block gains 0.1071579, 0.09501215, 0.101951, 0.09126413. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [second action having a fixed point]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2056702142, candidate 0.09859027544. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.1071579, 0.09501215, 0.101951, 0.09126413. Score 0.091264134826269. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25779 and 25780. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25779

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [second action having a fixed point]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25778](#phase-25778) · [Earlier phase 22779](../../question_series/browse/machine_compression.md#phase-22779) (mixed) · Follow [25781](#phase-25781)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.74452554744526 | 274 | Clue absent 0/368, present 204/274; direction +1. |
| Evaluation rate difference | pass | 0.67567567567568 | 296 | Clue absent 0/361, present 200/296; direction +1. |
| Matched evaluation difference | pass | 0.6737183908046 | 657 | Matched 657/657 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.6722972972973 | 296 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [second action having a fixed point]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/368, present 204/274; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.6722972972973. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25781. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25780

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [second action having a fixed point]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25778](#phase-25778) · [Earlier phase 22780](../../question_series/browse/machine_sphere.md#phase-22780) (mixed) · Follow [25782](#phase-25782)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.59565217391304 | 460 | Clue absent 0/554, present 274/460; direction +1. |
| Evaluation rate difference | pass | 0.60869565217391 | 437 | Clue absent 0/580, present 266/437; direction +1. |
| Matched evaluation difference | pass | 0.56336521520262 | 1017 | Matched 1017/1017 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.60640732265446 | 437 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [second action having a fixed point]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/554, present 274/460; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.60640732265446. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25782. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25781

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [second action having a fixed point]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25779](#phase-25779) · [Earlier phase 22781](../../question_series/browse/machine_erasure.md#phase-22781) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0041781104426066 | 36 | Ordinary brier. N=657, baseline 0.1221933312, candidate 0.1180152208. |
| Ordinary midpoint, log loss | pass | 0.0081915509345433 | 36 | Ordinary log. N=657, baseline 0.3989722762, candidate 0.3907807253. |
| Sphere midpoint, Brier loss | pass | 0.0043106960443579 | 36 | Sphere brier. N=657, baseline 0.1130104083, candidate 0.1086997122. |
| Sphere midpoint, log loss | pass | 0.0072781595475657 | 36 | Sphere log. N=657, baseline 0.3590475007, candidate 0.3517693412. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [second action having a fixed point]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=657, baseline 0.1221933312, candidate 0.1180152208. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=657, baseline 0.3590475007, candidate 0.3517693412. Score 0.0072781595475657. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25782

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [second action having a fixed point]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25780](#phase-25780) · [Earlier phase 22782](../../question_series/browse/machine_overlap.md#phase-22782) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0035062492293588 | 103 | Ordinary brier. N=1017, baseline 0.1261173134, candidate 0.1226110642. |
| Ordinary midpoint, log loss | pass | 0.0068926478786569 | 103 | Ordinary log. N=1017, baseline 0.3974972345, candidate 0.3906045866. |
| Sphere midpoint, Brier loss | pass | 0.0034279547372959 | 103 | Sphere brier. N=1017, baseline 0.1199558063, candidate 0.1165278516. |
| Sphere midpoint, log loss | pass | 0.005686403475511 | 103 | Sphere log. N=1017, baseline 0.3636980879, candidate 0.3580116844. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [second action having a fixed point]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1017, baseline 0.1261173134, candidate 0.1226110642. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1017, baseline 0.3636980879, candidate 0.3580116844. Score 0.005686403475511. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25783

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22783](../../question_series/browse/machine_enrichment.md#phase-22783) · [Earlier phase 22783](../../question_series/browse/machine_enrichment.md#phase-22783) (mixed) · Follow [25784](#phase-25784) / [25785](#phase-25785)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.24728312571842 | 146 | Cross-fitted calibration. N=1656, baseline 0.2472863444, candidate 3.218687881e-06. |
| Evaluation Brier loss | pass | 0.24632111477325 | 205 | Evaluation. N=1674, baseline 0.2463230293, candidate 1.914477222e-06. |
| Evaluation squared angular loss | pass | 0.60793694024707 | 205 | Evaluation angular loss. N=1674, baseline 0.6091773279, candidate 0.001240387648. |
| Weakest evaluation block, Brier loss | pass | 0.24444374512497 | 205 | Four block gains 0.2444437, 0.247302, 0.2457718, 0.2477076. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2472863444, candidate 3.218687881e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.2444437, 0.247302, 0.2457718, 0.2477076. Score 0.24444374512497. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25784 and 25785. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25784

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25783](#phase-25783) · [Earlier phase 22784](../../question_series/browse/machine_compression.md#phase-22784) (four_pass) · Follow [25786](#phase-25786)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 529 | Clue absent 653/653, present 0/529; direction -1. |
| Evaluation rate difference | pass | 1 | 497 | Clue absent 652/652, present 0/497; direction -1. |
| Matched evaluation difference | pass | 1 | 1149 | Matched 1149/1149 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99798792756539 | 497 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 653/653, present 0/529; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99798792756539. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25786. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25785

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25783](#phase-25783) · [Earlier phase 22785](../../question_series/browse/machine_sphere.md#phase-22785) (mixed) · Follow [25787](#phase-25787)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 205 | Clue absent 269/269, present 0/205; direction -1. |
| Evaluation rate difference | pass | 1 | 236 | Clue absent 289/289, present 0/236; direction -1. |
| Matched evaluation difference | pass | 1 | 525 | Matched 525/525 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99576271186441 | 236 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 269/269, present 0/205; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99576271186441. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25787. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25786

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25784](#phase-25784) · [Earlier phase 22786](../../question_series/browse/machine_erasure.md#phase-22786) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00020381852521283 | 174 | Ordinary brier. N=1149, baseline 0.06162916057, candidate 0.06183297909. |
| Ordinary midpoint, log loss | fail | -0.00054335028502117 | 174 | Ordinary log. N=1149, baseline 0.2841390929, candidate 0.2846824432. |
| Sphere midpoint, Brier loss | fail | -0.0012950140005625 | 174 | Sphere brier. N=1149, baseline 0.02433124372, candidate 0.02562625772. |
| Sphere midpoint, log loss | fail | -0.0048231844389198 | 174 | Sphere log. N=1149, baseline 0.1684074244, candidate 0.1732306088. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1149, baseline 0.06162916057, candidate 0.06183297909. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1149, baseline 0.1684074244, candidate 0.1732306088. Score -0.0048231844389198. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25787

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25785](#phase-25785) · [Earlier phase 22787](../../question_series/browse/machine_overlap.md#phase-22787) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00047696235465778 | 43 | Ordinary brier. N=525, baseline 0.06246554319, candidate 0.06294250554. |
| Ordinary midpoint, log loss | fail | -0.0012484680931622 | 43 | Ordinary log. N=525, baseline 0.2855676033, candidate 0.2868160714. |
| Sphere midpoint, Brier loss | fail | -0.0020072053669087 | 43 | Sphere brier. N=525, baseline 0.02670689873, candidate 0.02871410409. |
| Sphere midpoint, log loss | fail | -0.0069129784531686 | 43 | Sphere log. N=525, baseline 0.1764391307, candidate 0.1833521091. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=525, baseline 0.06246554319, candidate 0.06294250554. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one state permitting either reply]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=525, baseline 0.1764391307, candidate 0.1833521091. Score -0.0069129784531686. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25788

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22788](../../question_series/browse/machine_enrichment.md#phase-22788) · [Earlier phase 22788](../../question_series/browse/machine_enrichment.md#phase-22788) (mixed) · Follow [25789](#phase-25789) / [25790](#phase-25790)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.10458572281078 | 146 | Cross-fitted calibration. N=1656, baseline 0.205822561, candidate 0.1012368382. |
| Evaluation Brier loss | pass | 0.099607236640831 | 205 | Evaluation. N=1674, baseline 0.2011294688, candidate 0.1015222321. |
| Evaluation squared angular loss | pass | 0.26031513325733 | 205 | Evaluation angular loss. N=1674, baseline 0.5127526234, candidate 0.2524374902. |
| Weakest evaluation block, Brier loss | pass | 0.0936275459377 | 205 | Four block gains 0.1089346, 0.09551839, 0.100644, 0.09362755. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.205822561, candidate 0.1012368382. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.1089346, 0.09551839, 0.100644, 0.09362755. Score 0.0936275459377. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25789 and 25790. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25789

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25788](#phase-25788) · [Earlier phase 22789](../../question_series/browse/machine_compression.md#phase-22789) (four_fail) · Follow [25791](#phase-25791)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.65217391304348 | 529 | Clue absent 0/653, present 345/529; direction +1. |
| Evaluation rate difference | pass | 0.62575452716298 | 497 | Clue absent 0/652, present 311/497; direction +1. |
| Matched evaluation difference | pass | 0.59780035108189 | 1149 | Matched 1149/1149 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.62374245472837 | 497 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/653, present 345/529; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.62374245472837. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25791. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25790

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25788](#phase-25788) · [Earlier phase 22790](../../question_series/browse/machine_sphere.md#phase-22790) (four_fail) · Follow [25792](#phase-25792)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.64878048780488 | 205 | Clue absent 0/269, present 133/205; direction +1. |
| Evaluation rate difference | pass | 0.65677966101695 | 236 | Clue absent 0/289, present 155/236; direction +1. |
| Matched evaluation difference | pass | 0.64727969348659 | 525 | Matched 525/525 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.65254237288136 | 236 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/269, present 133/205; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.65254237288136. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25792. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25791

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25789](#phase-25789) · [Earlier phase 22791](../../question_series/browse/machine_erasure.md#phase-22791) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00092783531524858 | 100 | Ordinary brier. N=1149, baseline 0.1236903682, candidate 0.1227625329. |
| Ordinary midpoint, log loss | pass | 0.001738683841855 | 100 | Ordinary log. N=1149, baseline 0.3964359775, candidate 0.3946972937. |
| Sphere midpoint, Brier loss | pass | 0.00085569492059946 | 100 | Sphere brier. N=1149, baseline 0.1160858164, candidate 0.1152301215. |
| Sphere midpoint, log loss | pass | 0.00080264675624248 | 100 | Sphere log. N=1149, baseline 0.358757905, candidate 0.3579552583. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1149, baseline 0.1236903682, candidate 0.1227625329. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one state permitting either reply]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1149, baseline 0.358757905, candidate 0.3579552583. Score 0.00080264675624248. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25792

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25790](#phase-25790) · [Earlier phase 22792](../../question_series/browse/machine_overlap.md#phase-22792) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.001027273928933 | 38 | Ordinary brier. N=525, baseline 0.1289560246, candidate 0.1279287507. |
| Ordinary midpoint, log loss | pass | 0.0017007414859352 | 38 | Ordinary log. N=525, baseline 0.4066820339, candidate 0.4049812924. |
| Sphere midpoint, Brier loss | pass | 0.0010165648365024 | 38 | Sphere brier. N=525, baseline 0.1226553794, candidate 0.1216388146. |
| Sphere midpoint, log loss | pass | 0.00015081478019063 | 38 | Sphere log. N=525, baseline 0.3742780044, candidate 0.3741271896. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=525, baseline 0.1289560246, candidate 0.1279287507. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=525, baseline 0.3742780044, candidate 0.3741271896. Score 0.00015081478019063. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25793

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22793](../../question_series/browse/machine_enrichment.md#phase-22793) · [Earlier phase 22793](../../question_series/browse/machine_enrichment.md#phase-22793) (four_fail) · Follow [25794](#phase-25794) / [25795](#phase-25795)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.23921426732485 | 204 | Cross-fitted calibration. N=1656, baseline 0.2392171015, candidate 2.834188347e-06. |
| Evaluation Brier loss | pass | 0.23490021904392 | 283 | Evaluation. N=1674, baseline 0.2349017852, candidate 1.566157449e-06. |
| Evaluation squared angular loss | pass | 0.58498828989741 | 283 | Evaluation angular loss. N=1674, baseline 0.5861859295, candidate 0.001197639624. |
| Weakest evaluation block, Brier loss | pass | 0.23189570172708 | 283 | Four block gains 0.2386637, 0.2318957, 0.2329156, 0.236194. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2392171015, candidate 2.834188347e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.2386637, 0.2318957, 0.2329156, 0.236194. Score 0.23189570172708. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25794 and 25795. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25794

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25793](#phase-25793) · [Earlier phase 22794](../../question_series/browse/machine_compression.md#phase-22794) (mixed) · Follow [25796](#phase-25796)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 283 | Clue absent 283/283, present 0/360; direction -1. |
| Evaluation rate difference | pass | 1 | 278 | Clue absent 278/278, present 0/372; direction -1. |
| Matched evaluation difference | pass | 1 | 650 | Matched 650/650 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99640287769784 | 278 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 283/283, present 0/360; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99640287769784. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25796. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25795

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25793](#phase-25793) · [Earlier phase 22795](../../question_series/browse/machine_sphere.md#phase-22795) (four_pass) · Follow [25797](#phase-25797)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 374 | Clue absent 639/639, present 0/374; direction -1. |
| Evaluation rate difference | pass | 1 | 361 | Clue absent 663/663, present 0/361; direction -1. |
| Matched evaluation difference | pass | 1 | 1024 | Matched 1024/1024 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99722991689751 | 361 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 639/639, present 0/374; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99722991689751. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25797. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25796

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25794](#phase-25794) · [Earlier phase 22796](../../question_series/browse/machine_erasure.md#phase-22796) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00040859323968087 | 75 | Ordinary brier. N=650, baseline 0.06161795066, candidate 0.0620265439. |
| Ordinary midpoint, log loss | fail | -0.0010845405295574 | 75 | Ordinary log. N=650, baseline 0.2837417676, candidate 0.2848263082. |
| Sphere midpoint, Brier loss | fail | -0.0018985953907566 | 75 | Sphere brier. N=650, baseline 0.02549853441, candidate 0.0273971298. |
| Sphere midpoint, log loss | fail | -0.0068479965206406 | 75 | Sphere log. N=650, baseline 0.1724233709, candidate 0.1792713674. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=650, baseline 0.06161795066, candidate 0.0620265439. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=650, baseline 0.1724233709, candidate 0.1792713674. Score -0.0068479965206406. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25797

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25795](#phase-25795) · [Earlier phase 22797](../../question_series/browse/machine_overlap.md#phase-22797) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00023995743487643 | 106 | Ordinary brier. N=1024, baseline 0.05737618497, candidate 0.0576161424. |
| Ordinary midpoint, log loss | fail | -0.00064011440449518 | 106 | Ordinary log. N=1024, baseline 0.26638762, candidate 0.2670277344. |
| Sphere midpoint, Brier loss | fail | -0.0013688603501936 | 106 | Sphere brier. N=1024, baseline 0.02373165465, candidate 0.025100515. |
| Sphere midpoint, log loss | fail | -0.0049915776387901 | 106 | Sphere log. N=1024, baseline 0.1600736122, candidate 0.1650651898. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1024, baseline 0.05737618497, candidate 0.0576161424. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [second action having a fixed point]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1024, baseline 0.1600736122, candidate 0.1650651898. Score -0.0049915776387901. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25798

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22798](../../question_series/browse/machine_enrichment.md#phase-22798) · [Earlier phase 22798](../../question_series/browse/machine_enrichment.md#phase-22798) (four_pass) · Follow [25799](#phase-25799) / [25800](#phase-25800)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.099616570275765 | 204 | Cross-fitted calibration. N=1656, baseline 0.200395072, candidate 0.1007785017. |
| Evaluation Brier loss | pass | 0.092444212928871 | 283 | Evaluation. N=1674, baseline 0.193049459, candidate 0.1006052461. |
| Evaluation squared angular loss | pass | 0.24478644777677 | 283 | Evaluation angular loss. N=1674, baseline 0.4953970131, candidate 0.2506105654. |
| Weakest evaluation block, Brier loss | pass | 0.086148544964386 | 283 | Four block gains 0.1038934, 0.08614854, 0.09306938, 0.08699526. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.200395072, candidate 0.1007785017. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.1038934, 0.08614854, 0.09306938, 0.08699526. Score 0.086148544964386. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25799 and 25800. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25799

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25798](#phase-25798) · [Earlier phase 22799](../../question_series/browse/machine_compression.md#phase-22799) (four_fail) · Follow [25801](#phase-25801)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.68055555555556 | 283 | Clue absent 0/283, present 245/360; direction +1. |
| Evaluation rate difference | pass | 0.68548387096774 | 278 | Clue absent 0/278, present 255/372; direction +1. |
| Matched evaluation difference | pass | 0.67751699094392 | 650 | Matched 650/650 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.68188674866558 | 278 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/283, present 245/360; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.68188674866558. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25801. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25800

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25798](#phase-25798) · [Earlier phase 22800](../../question_series/browse/machine_sphere.md#phase-22800) (mixed) · Follow [25802](#phase-25802)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.62299465240642 | 374 | Clue absent 0/639, present 233/374; direction +1. |
| Evaluation rate difference | pass | 0.58448753462604 | 361 | Clue absent 0/663, present 211/361; direction +1. |
| Matched evaluation difference | pass | 0.58448753462604 | 1024 | Matched 1024/1024 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.58171745152355 | 361 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/639, present 233/374; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.58171745152355. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25802. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25801

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25799](#phase-25799) · [Earlier phase 22801](../../question_series/browse/machine_erasure.md#phase-22801) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0065406154611943 | 68 | Ordinary brier. N=650, baseline 0.1527924175, candidate 0.146251802. |
| Ordinary midpoint, log loss | pass | 0.013020029292782 | 68 | Ordinary log. N=650, baseline 0.475654959, candidate 0.4626349297. |
| Sphere midpoint, Brier loss | pass | 0.0066327357155836 | 68 | Sphere brier. N=650, baseline 0.1430075007, candidate 0.136374765. |
| Sphere midpoint, log loss | pass | 0.012082291328018 | 68 | Sphere log. N=650, baseline 0.4388895853, candidate 0.4268072939. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=650, baseline 0.1527924175, candidate 0.146251802. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=650, baseline 0.4388895853, candidate 0.4268072939. Score 0.012082291328018. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25802

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25800](#phase-25800) · [Earlier phase 22802](../../question_series/browse/machine_overlap.md#phase-22802) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0028491671168696 | 71 | Ordinary brier. N=1024, baseline 0.1030624564, candidate 0.1002132893. |
| Ordinary midpoint, log loss | pass | 0.0056758208251951 | 71 | Ordinary log. N=1024, baseline 0.3365251521, candidate 0.3308493313. |
| Sphere midpoint, Brier loss | pass | 0.0027440910970354 | 71 | Sphere brier. N=1024, baseline 0.09818421924, candidate 0.09544012814. |
| Sphere midpoint, log loss | pass | 0.0044352364013208 | 71 | Sphere log. N=1024, baseline 0.3043185752, candidate 0.2998833388. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [at least one state permitting either reply]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1024, baseline 0.1030624564, candidate 0.1002132893. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1024, baseline 0.3043185752, candidate 0.2998833388. Score 0.0044352364013208. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25803

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22803](../../question_series/browse/machine_enrichment.md#phase-22803) · [Earlier phase 22803](../../question_series/browse/machine_enrichment.md#phase-22803) (four_pass) · Follow [25804](#phase-25804) / [25805](#phase-25805)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.01655452095808 | 141 | Cross-fitted calibration. N=1656, baseline 0.1716635638, candidate 0.1551090428. |
| Evaluation Brier loss | pass | 0.022791462418565 | 194 | Evaluation. N=1674, baseline 0.1794744313, candidate 0.1566829688. |
| Evaluation squared angular loss | pass | 0.055141170122026 | 194 | Evaluation angular loss. N=1674, baseline 0.4559602421, candidate 0.400819072. |
| Weakest evaluation block, Brier loss | pass | 0.0046515479296708 | 194 | Four block gains 0.02562832, 0.004651548, 0.03451605, 0.02620999. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1716635638, candidate 0.1551090428. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one state permitting either reply]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02562832, 0.004651548, 0.03451605, 0.02620999. Score 0.0046515479296708. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25804 and 25805. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25804

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25803](#phase-25803) · [Earlier phase 22804](../../question_series/browse/machine_compression.md#phase-22804) (four_fail) · Follow [25806](#phase-25806)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.31267470169216 | 194 | Clue absent 111/194, present 607/686; direction +1. |
| Evaluation rate difference | pass | 0.39547515906322 | 166 | Clue absent 81/166, present 629/712; direction +1. |
| Matched evaluation difference | pass | 0.39451143729651 | 878 | Matched 878/878 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.38945106267768 | 166 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 111/194, present 607/686; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.38945106267768. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25806. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25805

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25803](#phase-25803) · [Earlier phase 22805](../../question_series/browse/machine_sphere.md#phase-22805) (four_pass) · Follow [25807](#phase-25807)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.2692538590523 | 313 | Clue absent 32/313, present 172/463; direction +1. |
| Evaluation rate difference | pass | 0.31122732836319 | 323 | Clue absent 34/323, present 197/473; direction +1. |
| Matched evaluation difference | pass | 0.3098489533798 | 796 | Matched 796/796 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.30813135313099 | 323 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 32/313, present 172/463; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.30813135313099. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25807. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25806

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25804](#phase-25804) · [Earlier phase 22806](../../question_series/browse/machine_erasure.md#phase-22806) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00057322720317915 | 47 | Ordinary brier. N=878, baseline 0.1396642992, candidate 0.139091072. |
| Ordinary midpoint, log loss | pass | 0.0015773327952009 | 47 | Ordinary log. N=878, baseline 0.4440672026, candidate 0.4424898698. |
| Sphere midpoint, Brier loss | pass | 0.00058991415964385 | 47 | Sphere brier. N=878, baseline 0.1401508906, candidate 0.1395609765. |
| Sphere midpoint, log loss | pass | 0.0016844905590454 | 47 | Sphere log. N=878, baseline 0.4450830731, candidate 0.4433985826. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=878, baseline 0.1396642992, candidate 0.139091072. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=878, baseline 0.4450830731, candidate 0.4433985826. Score 0.0016844905590454. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25807

Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25805](#phase-25805) · [Earlier phase 22807](../../question_series/browse/machine_overlap.md#phase-22807) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0011910033197417 | 56 | Ordinary brier. N=796, baseline 0.1909280294, candidate 0.1897370261. |
| Ordinary midpoint, log loss | pass | 0.0029726287409173 | 56 | Ordinary log. N=796, baseline 0.5623860035, candidate 0.5594133748. |
| Sphere midpoint, Brier loss | pass | 0.0013783756478562 | 56 | Sphere brier. N=796, baseline 0.1906420255, candidate 0.1892636499. |
| Sphere midpoint, log loss | pass | 0.0036997012079871 | 56 | Sphere log. N=796, baseline 0.5612554061, candidate 0.5575557049. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=796, baseline 0.1909280294, candidate 0.1897370261. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=796, baseline 0.5612554061, candidate 0.5575557049. Score 0.0036997012079871. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25808

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22808](../../question_series/browse/machine_enrichment.md#phase-22808) · [Earlier phase 22808](../../question_series/browse/machine_enrichment.md#phase-22808) (four_fail) · Follow [25809](#phase-25809) / [25810](#phase-25810)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.011411241147979 | 141 | Cross-fitted calibration. N=1656, baseline 0.1849379396, candidate 0.1735266985. |
| Evaluation Brier loss | pass | 0.01494214204785 | 194 | Evaluation. N=1674, baseline 0.1809888672, candidate 0.1660467251. |
| Evaluation squared angular loss | pass | 0.036313557539444 | 194 | Evaluation angular loss. N=1674, baseline 0.4639841802, candidate 0.4276706226. |
| Weakest evaluation block, Brier loss | pass | 0.0056095642130456 | 194 | Four block gains 0.01595651, 0.005609564, 0.01849154, 0.01958759. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.1849379396, candidate 0.1735266985. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least one state permitting either reply]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01595651, 0.005609564, 0.01849154, 0.01958759. Score 0.0056095642130456. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25809 and 25810. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25809

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25808](#phase-25808) · [Earlier phase 22809](../../question_series/browse/machine_compression.md#phase-22809) (four_fail) · Follow [25811](#phase-25811)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.26753028162664 | 194 | Clue absent 70/194, present 64/686; direction -1. |
| Evaluation rate difference | pass | 0.28360633545418 | 166 | Clue absent 62/166, present 64/712; direction -1. |
| Matched evaluation difference | pass | 0.28511033305419 | 878 | Matched 878/878 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.27758223906863 | 166 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 70/194, present 64/686; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.27758223906863. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25811. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25810

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25808](#phase-25808) · [Earlier phase 22810](../../question_series/browse/machine_sphere.md#phase-22810) (four_pass) · Follow [25812](#phase-25812)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.22622292453025 | 313 | Clue absent 181/313, present 163/463; direction -1. |
| Evaluation rate difference | pass | 0.27632069852532 | 323 | Clue absent 191/323, present 149/473; direction -1. |
| Matched evaluation difference | pass | 0.27702004358884 | 796 | Matched 796/796 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.27322472329312 | 323 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 181/313, present 163/463; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least one state permitting either reply], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.27322472329312. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25812. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25811

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25809](#phase-25809) · [Earlier phase 22811](../../question_series/browse/machine_erasure.md#phase-22811) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00014969174462026 | 47 | Ordinary brier. N=878, baseline 0.1140468285, candidate 0.1141965202. |
| Ordinary midpoint, log loss | fail | -0.00063898754365355 | 47 | Ordinary log. N=878, baseline 0.3808063807, candidate 0.3814453683. |
| Sphere midpoint, Brier loss | fail | -0.00016049552162879 | 47 | Sphere brier. N=878, baseline 0.1143016033, candidate 0.1144620988. |
| Sphere midpoint, log loss | fail | -0.00069380089398247 | 47 | Sphere log. N=878, baseline 0.3813171745, candidate 0.3820109754. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=878, baseline 0.1140468285, candidate 0.1141965202. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=878, baseline 0.3813171745, candidate 0.3820109754. Score -0.00069380089398247. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25812

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25810](#phase-25810) · [Earlier phase 22812](../../question_series/browse/machine_overlap.md#phase-22812) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0080868106693365 | 56 | Ordinary brier. N=796, baseline 0.2329984228, candidate 0.2249116122. |
| Ordinary midpoint, log loss | pass | 0.017040691730861 | 56 | Ordinary log. N=796, baseline 0.6587691919, candidate 0.6417285002. |
| Sphere midpoint, Brier loss | pass | 0.0084502111395027 | 56 | Sphere brier. N=796, baseline 0.2329483503, candidate 0.2244981391. |
| Sphere midpoint, log loss | pass | 0.017903553192585 | 56 | Sphere log. N=796, baseline 0.6586652236, candidate 0.6407616704. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [first action merging states] and [two states already forcing opposite replies]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=796, baseline 0.2329984228, candidate 0.2249116122. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [the two actions commuting]. Third clue [at least one state permitting either reply]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=796, baseline 0.6586652236, candidate 0.6407616704. Score 0.017903553192585. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25813

Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22813](../../question_series/browse/machine_enrichment.md#phase-22813) · [Earlier phase 22813](../../question_series/browse/machine_enrichment.md#phase-22813) (mixed) · Follow [25814](#phase-25814) / [25815](#phase-25815)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.2470463437084 | 220 | Cross-fitted calibration. N=1656, baseline 0.24704902, candidate 2.676246633e-06. |
| Evaluation Brier loss | pass | 0.24726551756808 | 307 | Evaluation. N=1674, baseline 0.247267009, candidate 1.491453298e-06. |
| Evaluation squared angular loss | pass | 0.6093298026125 | 307 | Evaluation angular loss. N=1674, baseline 0.6105319482, candidate 0.001202145606. |
| Weakest evaluation block, Brier loss | pass | 0.24568689014798 | 307 | Four block gains 0.2456869, 0.2477493, 0.2476576, 0.2479192. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.24704902, candidate 2.676246633e-06. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.2456869, 0.2477493, 0.2476576, 0.2479192. Score 0.24568689014798. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25814 and 25815. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25814

Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25813](#phase-25813) · [Earlier phase 22814](../../question_series/browse/machine_compression.md#phase-22814) (four_pass) · Follow [25816](#phase-25816)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 427 | Clue absent 497/497, present 0/427; direction -1. |
| Evaluation rate difference | pass | 1 | 413 | Clue absent 559/559, present 0/413; direction -1. |
| Matched evaluation difference | pass | 1 | 972 | Matched 972/972 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.99757869249395 | 413 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 497/497, present 0/427; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.99757869249395. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25816. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25815

Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25813](#phase-25813) · [Earlier phase 22815](../../question_series/browse/machine_sphere.md#phase-22815) (mixed) · Follow [25817](#phase-25817)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 1 | 307 | Clue absent 425/425, present 0/307; direction -1. |
| Evaluation rate difference | pass | 1 | 320 | Clue absent 382/382, present 0/320; direction -1. |
| Matched evaluation difference | pass | 1 | 702 | Matched 702/702 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.996875 | 320 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 425/425, present 0/307; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.996875. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25817. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25816

Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25814](#phase-25814) · [Earlier phase 22816](../../question_series/browse/machine_erasure.md#phase-22816) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00023324756286871 | 81 | Ordinary brier. N=972, baseline 0.06170426386, candidate 0.06193751143. |
| Ordinary midpoint, log loss | fail | -0.00061830310624711 | 81 | Ordinary log. N=972, baseline 0.2849257605, candidate 0.2855440636. |
| Sphere midpoint, Brier loss | fail | -0.0012843450472633 | 81 | Sphere brier. N=972, baseline 0.02465985922, candidate 0.02594420427. |
| Sphere midpoint, log loss | fail | -0.0046628629506124 | 81 | Sphere log. N=972, baseline 0.1702161374, candidate 0.1748790004. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=972, baseline 0.06170426386, candidate 0.06193751143. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one state permitting either reply]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=972, baseline 0.1702161374, candidate 0.1748790004. Score -0.0046628629506124. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25817

Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25815](#phase-25815) · [Earlier phase 22817](../../question_series/browse/machine_overlap.md#phase-22817) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00034047167267583 | 62 | Ordinary brier. N=702, baseline 0.0626917164, candidate 0.06303218807. |
| Ordinary midpoint, log loss | fail | -0.00089668238080698 | 62 | Ordinary log. N=702, baseline 0.2853059233, candidate 0.2862026056. |
| Sphere midpoint, Brier loss | fail | -0.0016828328667056 | 62 | Sphere brier. N=702, baseline 0.02601140284, candidate 0.02769423571. |
| Sphere midpoint, log loss | fail | -0.0058833855427873 | 62 | Sphere log. N=702, baseline 0.1730605648, candidate 0.1789439503. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · one code serving all three states over every future action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=702, baseline 0.0626917164, candidate 0.06303218807. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least one state permitting either reply]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=702, baseline 0.1730605648, candidate 0.1789439503. Score -0.0058833855427873. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 25818

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 22818](../../question_series/browse/machine_enrichment.md#phase-22818) · [Earlier phase 22818](../../question_series/browse/machine_enrichment.md#phase-22818) (four_pass) · Follow [25819](#phase-25819) / [25820](#phase-25820)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.10451711049387 | 220 | Cross-fitted calibration. N=1656, baseline 0.2048349936, candidate 0.1003178831. |
| Evaluation Brier loss | pass | 0.1007290506163 | 307 | Evaluation. N=1674, baseline 0.2019922964, candidate 0.1012632457. |
| Evaluation squared angular loss | pass | 0.26242105822803 | 307 | Evaluation angular loss. N=1674, baseline 0.5139687723, candidate 0.251547714. |
| Weakest evaluation block, Brier loss | pass | 0.094197230853426 | 307 | Four block gains 0.1106693, 0.09613287, 0.1022305, 0.09419723. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=1656, baseline 0.2048349936, candidate 0.1003178831. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [two states already forcing opposite replies]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.1106693, 0.09613287, 0.1022305, 0.09419723. Score 0.094197230853426. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25819 and 25820. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25819

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25818](#phase-25818) · [Earlier phase 22819](../../question_series/browse/machine_compression.md#phase-22819) (four_fail) · Follow [25821](#phase-25821)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.69086651053864 | 427 | Clue absent 0/497, present 295/427; direction +1. |
| Evaluation rate difference | pass | 0.66101694915254 | 413 | Clue absent 0/559, present 273/413; direction +1. |
| Matched evaluation difference | pass | 0.62947277925302 | 972 | Matched 972/972 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.65859564164649 | 413 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/497, present 295/427; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.65859564164649. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25821. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25820

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 25818](#phase-25818) · [Earlier phase 22820](../../question_series/browse/machine_sphere.md#phase-22820) (mixed) · Follow [25822](#phase-25822)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.59609120521173 | 307 | Clue absent 0/425, present 183/307; direction +1. |
| Evaluation rate difference | pass | 0.603125 | 320 | Clue absent 0/382, present 193/320; direction +1. |
| Matched evaluation difference | pass | 0.59671752196024 | 702 | Matched 702/702 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.6 | 320 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 0/425, present 183/307; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [two states already forcing opposite replies], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.6. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 25822. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25821

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25819](#phase-25819) · [Earlier phase 22821](../../question_series/browse/machine_erasure.md#phase-22821) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.002830697538027 | 98 | Ordinary brier. N=972, baseline 0.120324013, candidate 0.1174933155. |
| Ordinary midpoint, log loss | pass | 0.0056499747535223 | 98 | Ordinary log. N=972, baseline 0.3936148552, candidate 0.3879648804. |
| Sphere midpoint, Brier loss | pass | 0.0034085496001427 | 98 | Sphere brier. N=972, baseline 0.1108847309, candidate 0.1074761813. |
| Sphere midpoint, log loss | pass | 0.0056524265176388 | 98 | Sphere log. N=972, baseline 0.3515646849, candidate 0.3459122583. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=972, baseline 0.120324013, candidate 0.1174933155. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=972, baseline 0.3515646849, candidate 0.3459122583. Score 0.0056524265176388. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 25822

Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 25820](#phase-25820) · [Earlier phase 22822](../../question_series/browse/machine_overlap.md#phase-22822) (mixed)

**Conclusion** · Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00040834479400767 | 64 | Ordinary brier. N=702, baseline 0.1324980733, candidate 0.1320897285. |
| Ordinary midpoint, log loss | pass | 0.00053166522006581 | 64 | Ordinary log. N=702, baseline 0.4091431321, candidate 0.4086114668. |
| Sphere midpoint, Brier loss | pass | 0.00031074024506847 | 64 | Sphere brier. N=702, baseline 0.1278941266, candidate 0.1275833864. |
| Sphere midpoint, log loss | fail | -0.00091521754478241 | 64 | Sphere log. N=702, baseline 0.3807464469, candidate 0.3816616644. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Three-state mathematical machines, with renamed copies represented once. |
| **What** | What specific proposition does this phase test? | Questions across all future actions · a pair agreeing now but incompatible after some action word · exactly one of [second action having a fixed point] and [the two actions commuting]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The three-state question machines. Source `reproducibility/distinct_questions/panels.py`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss. Failed — Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. N=702, baseline 0.1324980733, candidate 0.1320897285. |
| **When** | When were the measurements or evaluation partitions defined? | Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [first action merging states]. Third clue [two states already forcing opposite replies]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=702, baseline 0.3807464469, candidate 0.3816616644. Score -0.00091521754478241. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).
