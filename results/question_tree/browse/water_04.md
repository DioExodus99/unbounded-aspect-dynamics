# Water exchange around an ion pair · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 23623

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20623](../../question_series/browse/water_enrichment.md#phase-20623) · [Earlier phase 20623](../../question_series/browse/water_enrichment.md#phase-20623) (four_pass) · Follow [23624](#phase-23624) / [23625](#phase-23625)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.026735157826206 | 58 | Cross-fitted calibration. N=556, baseline 0.2464217702, candidate 0.2196866123. |
| Evaluation Brier loss | pass | 0.023333463158964 | 80 | Evaluation. N=569, baseline 0.2379736502, candidate 0.214640187. |
| Evaluation squared angular loss | pass | 0.056516521241512 | 80 | Evaluation angular loss. N=569, baseline 0.5943185768, candidate 0.5378020556. |
| Weakest evaluation block, Brier loss | pass | 0.009815075651091 | 80 | Four block gains 0.03330679, 0.03264894, 0.02127613, 0.009815076. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2464217702, candidate 0.2196866123. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03330679, 0.03264894, 0.02127613, 0.009815076. Score 0.009815075651091. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23624 and 23625. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23624

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23623](#phase-23623) · [Earlier phase 20624](../../question_series/browse/water_compression.md#phase-20624) (mixed) · Follow [23626](#phase-23626)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.37514359997581 | 149 | Clue absent 97/222, present 121/149; direction +1. |
| Evaluation rate difference | pass | 0.36756263748055 | 171 | Clue absent 106/218, present 146/171; direction +1. |
| Matched evaluation difference | pass | 0.36947328336072 | 389 | Matched 389/389 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.36171468426418 | 171 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 97/222, present 121/149; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.36171468426418. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23626. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23625

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23623](#phase-23623) · [Earlier phase 20625](../../question_series/browse/water_sphere.md#phase-20625) (four_fail) · Follow [23627](#phase-23627)

**Conclusion** · Supported — Calibration rate difference, Matched evaluation difference. Failed — Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23214285714286 | 80 | Clue absent 69/105, present 34/80; direction -1. |
| Evaluation rate difference | fail | 0.098214285714286 | 84 | Clue absent 54/96, present 39/84; direction -1. |
| Matched evaluation difference | pass | 0.10907992873751 | 177 | Matched 177/180 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.086309523809524 | 84 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Matched evaluation difference. Failed — Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 69/105, present 34/80; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.086309523809524. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23627. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 23626

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23624](#phase-23624) · [Earlier phase 20626](../../question_series/browse/water_erasure.md#phase-20626) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00018604511004536 | 72 | Ordinary brier. N=389, baseline 0.2058259113, candidate 0.2060119564. |
| Ordinary midpoint, log loss | fail | -0.00030483260816272 | 72 | Ordinary log. N=389, baseline 0.6006654392, candidate 0.6009702718. |
| Sphere midpoint, Brier loss | fail | -0.0001436587196007 | 72 | Sphere brier. N=389, baseline 0.2050019624, candidate 0.2051456212. |
| Sphere midpoint, log loss | fail | -0.0001734171477088 | 72 | Sphere log. N=389, baseline 0.5986953747, candidate 0.5988687919. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=389, baseline 0.2058259113, candidate 0.2060119564. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [shell angular spread above the calibration median]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=389, baseline 0.5986953747, candidate 0.5988687919. Score -0.0001734171477088. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23627

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23625](#phase-23625) · [Earlier phase 20627](../../question_series/browse/water_overlap.md#phase-20627) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00066749751139519 | 28 | Ordinary brier. N=180, baseline 0.2486709898, candidate 0.2480034923. |
| Ordinary midpoint, log loss | pass | 0.0013577816438828 | 28 | Ordinary log. N=180, baseline 0.6905493999, candidate 0.6891916183. |
| Sphere midpoint, Brier loss | pass | 0.00065347593753437 | 28 | Sphere brier. N=180, baseline 0.248694846, candidate 0.2480413701. |
| Sphere midpoint, log loss | pass | 0.0013264937888542 | 28 | Sphere log. N=180, baseline 0.690599552, candidate 0.6892730582. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=180, baseline 0.2486709898, candidate 0.2480034923. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=180, baseline 0.690599552, candidate 0.6892730582. Score 0.0013264937888542. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23628

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20628](../../question_series/browse/water_enrichment.md#phase-20628) · [Earlier phase 20628](../../question_series/browse/water_enrichment.md#phase-20628) (four_pass) · Follow [23629](#phase-23629) / [23630](#phase-23630)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.01546157204542 | 58 | Cross-fitted calibration. N=556, baseline 0.2424582152, candidate 0.2269966432. |
| Evaluation Brier loss | pass | 0.012629912964844 | 80 | Evaluation. N=569, baseline 0.2466077589, candidate 0.2339778459. |
| Evaluation squared angular loss | pass | 0.028785234292939 | 80 | Evaluation angular loss. N=569, baseline 0.6069691766, candidate 0.5781839423. |
| Weakest evaluation block, Brier loss | pass | 0.0030924863332359 | 80 | Four block gains 0.003092486, 0.02561625, 0.004008887, 0.01202261. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2424582152, candidate 0.2269966432. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.003092486, 0.02561625, 0.004008887, 0.01202261. Score 0.0030924863332359. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23629 and 23630. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23629

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23628](#phase-23628) · [Earlier phase 20629](../../question_series/browse/water_compression.md#phase-20629) (four_fail) · Follow [23631](#phase-23631)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23199709776891 | 149 | Clue absent 96/222, present 99/149; direction +1. |
| Evaluation rate difference | pass | 0.23330114276517 | 171 | Clue absent 83/218, present 105/171; direction +1. |
| Matched evaluation difference | pass | 0.22552811961358 | 389 | Matched 389/389 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.2274531895488 | 171 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 96/222, present 99/149; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.2274531895488. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23631. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23630

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23628](#phase-23628) · [Earlier phase 20630](../../question_series/browse/water_sphere.md#phase-20630) (four_pass) · Follow [23632](#phase-23632)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.29345238095238 | 80 | Clue absent 23/105, present 41/80; direction +1. |
| Evaluation rate difference | pass | 0.22916666666667 | 84 | Clue absent 26/96, present 42/84; direction +1. |
| Matched evaluation difference | pass | 0.21815381828064 | 177 | Matched 177/180 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.2172619047619 | 84 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 23/105, present 41/80; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.2172619047619. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23632. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23631

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23629](#phase-23629) · [Earlier phase 20631](../../question_series/browse/water_erasure.md#phase-20631) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00050941536063656 | 72 | Ordinary brier. N=389, baseline 0.2419074449, candidate 0.2424168602. |
| Ordinary midpoint, log loss | fail | -0.0010747851936704 | 72 | Ordinary log. N=389, baseline 0.6768724128, candidate 0.677947198. |
| Sphere midpoint, Brier loss | fail | -0.00053956926790946 | 72 | Sphere brier. N=389, baseline 0.2418815774, candidate 0.2424211467. |
| Sphere midpoint, log loss | fail | -0.0011390369216935 | 72 | Sphere log. N=389, baseline 0.6768194558, candidate 0.6779584927. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=389, baseline 0.2419074449, candidate 0.2424168602. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [shell angular spread above the calibration median]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=389, baseline 0.6768194558, candidate 0.6779584927. Score -0.0011390369216935. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23632

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23630](#phase-23630) · [Earlier phase 20632](../../question_series/browse/water_overlap.md#phase-20632) (four_fail)

**Conclusion** · Supported — Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -7.4685027738414e-05 | 28 | Ordinary brier. N=180, baseline 0.2244020543, candidate 0.2244767393. |
| Ordinary midpoint, log loss | pass | 0.00024868074927697 | 28 | Ordinary log. N=180, baseline 0.6398965272, candidate 0.6396478464. |
| Sphere midpoint, Brier loss | pass | 4.146940817093e-05 | 28 | Sphere brier. N=180, baseline 0.2244408817, candidate 0.2243994123. |
| Sphere midpoint, log loss | pass | 0.00053815158433879 | 28 | Sphere log. N=180, baseline 0.6399640313, candidate 0.6394258798. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss. Ordinary midpoint, Brier loss. Ordinary brier. N=180, baseline 0.2244020543, candidate 0.2244767393. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=180, baseline 0.6399640313, candidate 0.6394258798. Score 0.00053815158433879. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 23633

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20633](../../question_series/browse/water_enrichment.md#phase-20633) · [Earlier phase 20633](../../question_series/browse/water_enrichment.md#phase-20633) (mixed) · Follow [23634](#phase-23634) / [23635](#phase-23635)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.013318029177146 | 35 | Cross-fitted calibration. N=556, baseline 0.24775091, candidate 0.2344328808. |
| Evaluation Brier loss | pass | 0.013491221290076 | 48 | Evaluation. N=569, baseline 0.2395587651, candidate 0.2260675438. |
| Evaluation squared angular loss | pass | 0.031538615909031 | 48 | Evaluation angular loss. N=569, baseline 0.5970054885, candidate 0.5654668726. |
| Weakest evaluation block, Brier loss | pass | 0.0035787239811778 | 48 | Four block gains 0.03098831, 0.003578724, 0.02334463, 0.005499371. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.24775091, candidate 0.2344328808. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03098831, 0.003578724, 0.02334463, 0.005499371. Score 0.0035787239811778. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23634 and 23635. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23634

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23633](#phase-23633) · [Earlier phase 20634](../../question_series/browse/water_compression.md#phase-20634) (mixed) · Follow [23636](#phase-23636)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25309129176532 | 181 | Clue absent 130/273, present 132/181; direction +1. |
| Evaluation rate difference | pass | 0.26161567103772 | 213 | Clue absent 129/261, present 161/213; direction +1. |
| Matched evaluation difference | pass | 0.26606288654102 | 474 | Matched 474/474 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.25692083535697 | 213 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 130/273, present 132/181; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.25692083535697. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23636. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23635

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23633](#phase-23633) · [Earlier phase 20635](../../question_series/browse/water_sphere.md#phase-20635) (mixed) · Follow [23637](#phase-23637)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1875 | 48 | Clue absent 36/54, present 23/48; direction -1. |
| Evaluation rate difference | fail | 0.013477088948787 | 42 | Clue absent 31/53, present 24/42; direction -1. |
| Matched evaluation difference | fail | 0.00073260073260073 | 88 | Matched 88/95 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.010332434860737 | 42 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 36/54, present 23/48; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.010332434860737. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23637. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23636

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23634](#phase-23634) · [Earlier phase 20636](../../question_series/browse/water_erasure.md#phase-20636) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0011075741422802 | 80 | Ordinary brier. N=474, baseline 0.2259425488, candidate 0.2248349746. |
| Ordinary midpoint, log loss | pass | 0.0033628066939854 | 80 | Ordinary log. N=474, baseline 0.6437663058, candidate 0.6404034991. |
| Sphere midpoint, Brier loss | pass | 0.0015176589774212 | 80 | Sphere brier. N=474, baseline 0.2257668825, candidate 0.2242492235. |
| Sphere midpoint, log loss | pass | 0.0044209962476481 | 80 | Sphere log. N=474, baseline 0.6433774573, candidate 0.6389564611. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=474, baseline 0.2259425488, candidate 0.2248349746. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=474, baseline 0.6433774573, candidate 0.6389564611. Score 0.0044209962476481. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23637

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23635](#phase-23635) · [Earlier phase 20637](../../question_series/browse/water_overlap.md#phase-20637) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 95 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 95 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 95 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 95 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 95 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 95 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23638

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20638](../../question_series/browse/water_enrichment.md#phase-20638) · [Earlier phase 20638](../../question_series/browse/water_enrichment.md#phase-20638) (four_pass) · Follow [23639](#phase-23639) / [23640](#phase-23640)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.014456818848245 | 35 | Cross-fitted calibration. N=556, baseline 0.2493105871, candidate 0.2348537682. |
| Evaluation Brier loss | pass | 0.011872473642658 | 48 | Evaluation. N=569, baseline 0.2469147597, candidate 0.2350422861. |
| Evaluation squared angular loss | pass | 0.027724058382334 | 48 | Evaluation angular loss. N=569, baseline 0.6103739297, candidate 0.5826498713. |
| Weakest evaluation block, Brier loss | pass | 0.0031854064370336 | 48 | Four block gains 0.003185406, 0.0219415, 0.006360027, 0.01142269. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2493105871, candidate 0.2348537682. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.003185406, 0.0219415, 0.006360027, 0.01142269. Score 0.0031854064370336. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23639 and 23640. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23639

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23638](#phase-23638) · [Earlier phase 20639](../../question_series/browse/water_compression.md#phase-20639) (four_fail) · Follow [23641](#phase-23641)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.24708072774371 | 181 | Clue absent 106/273, present 115/181; direction +1. |
| Evaluation rate difference | pass | 0.25697479898548 | 213 | Clue absent 91/261, present 129/213; direction +1. |
| Matched evaluation difference | pass | 0.24372671023894 | 474 | Matched 474/474 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.25227996330473 | 213 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 106/273, present 115/181; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.25227996330473. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23641. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23640

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23638](#phase-23638) · [Earlier phase 20640](../../question_series/browse/water_sphere.md#phase-20640) (four_pass) · Follow [23642](#phase-23642)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.28009259259259 | 48 | Clue absent 13/54, present 25/48; direction +1. |
| Evaluation rate difference | fail | 0.088948787061995 | 42 | Clue absent 18/53, present 18/42; direction +1. |
| Matched evaluation difference | fail | 0.05970695970696 | 88 | Matched 88/95 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.065139263252471 | 42 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 13/54, present 25/48; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.065139263252471. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23642. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23641

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23639](#phase-23639) · [Earlier phase 20641](../../question_series/browse/water_erasure.md#phase-20641) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0007454376793799 | 80 | Ordinary brier. N=474, baseline 0.237651157, candidate 0.2383965947. |
| Ordinary midpoint, log loss | fail | -0.001451408178305 | 80 | Ordinary log. N=474, baseline 0.6683421952, candidate 0.6697936034. |
| Sphere midpoint, Brier loss | fail | -0.00072279349893897 | 80 | Sphere brier. N=474, baseline 0.2375936833, candidate 0.2383164768. |
| Sphere midpoint, log loss | fail | -0.0014026113414478 | 80 | Sphere log. N=474, baseline 0.6682254667, candidate 0.669628078. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=474, baseline 0.237651157, candidate 0.2383965947. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=474, baseline 0.6682254667, candidate 0.669628078. Score -0.0014026113414478. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23642

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23640](#phase-23640) · [Earlier phase 20642](../../question_series/browse/water_overlap.md#phase-20642) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 95 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 95 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 95 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 95 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 95 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 95 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23643

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20643](../../question_series/browse/water_enrichment.md#phase-20643) · [Earlier phase 20643](../../question_series/browse/water_enrichment.md#phase-20643) (four_pass) · Follow [23644](#phase-23644) / [23645](#phase-23645)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0068188195197359 | 24 | Cross-fitted calibration. N=556, baseline 0.2471148118, candidate 0.2402959923. |
| Evaluation Brier loss | pass | 0.013597361112271 | 36 | Evaluation. N=569, baseline 0.2383326437, candidate 0.2247352826. |
| Evaluation squared angular loss | pass | 0.027735095527627 | 36 | Evaluation angular loss. N=569, baseline 0.5949790116, candidate 0.567243916. |
| Weakest evaluation block, Brier loss | pass | 0.0071947276803745 | 36 | Four block gains 0.026568, 0.007194728, 0.01194899, 0.01270412. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2471148118, candidate 0.2402959923. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.026568, 0.007194728, 0.01194899, 0.01270412. Score 0.0071947276803745. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23644 and 23645. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23644

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23643](#phase-23643) · [Earlier phase 20644](../../question_series/browse/water_compression.md#phase-20644) (mixed) · Follow [23646](#phase-23646)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.19948186528497 | 193 | Clue absent 138/276, present 135/193; direction +1. |
| Evaluation rate difference | pass | 0.25384615384615 | 221 | Clue absent 134/260, present 170/221; direction +1. |
| Matched evaluation difference | pass | 0.25308005663668 | 481 | Matched 481/481 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.24932126696833 | 221 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 138/276, present 135/193; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.24932126696833. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23646. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23645

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23643](#phase-23643) · [Earlier phase 20645](../../question_series/browse/water_sphere.md#phase-20645) (four_fail) · Follow [23647](#phase-23647)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0065359477124183 | 36 | Clue absent 28/51, present 20/36; direction +1. |
| Evaluation rate difference | fail | -0.040305010893246 | 34 | Clue absent 26/54, present 15/34; direction +1. |
| Matched evaluation difference | fail | -0.078681552365763 | 83 | Matched 83/88 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.069716775599129 | 34 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 28/51, present 20/36; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.069716775599129. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23647. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23646

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23644](#phase-23644) · [Earlier phase 20646](../../question_series/browse/water_erasure.md#phase-20646) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.015601268493285 | 75 | Ordinary brier. N=481, baseline 0.2245729246, candidate 0.2089716561. |
| Ordinary midpoint, log loss | pass | 0.034853589272866 | 75 | Ordinary log. N=481, baseline 0.6411370431, candidate 0.6062834538. |
| Sphere midpoint, Brier loss | pass | 0.016809388080475 | 75 | Sphere brier. N=481, baseline 0.224453236, candidate 0.2076438479. |
| Sphere midpoint, log loss | pass | 0.037980362230049 | 75 | Sphere log. N=481, baseline 0.6408764673, candidate 0.6028961051. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=481, baseline 0.2245729246, candidate 0.2089716561. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=481, baseline 0.6408764673, candidate 0.6028961051. Score 0.037980362230049. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23647

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23645](#phase-23645) · [Earlier phase 20647](../../question_series/browse/water_overlap.md#phase-20647) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0036186637607898 | 7 | Ordinary brier. N=88, baseline 0.2560969438, candidate 0.2597156076. |
| Ordinary midpoint, log loss | fail | -0.0073110558480166 | 7 | Ordinary log. N=88, baseline 0.7053931401, candidate 0.7127041959. |
| Sphere midpoint, Brier loss | fail | -0.0036617603708978 | 7 | Sphere brier. N=88, baseline 0.2560969829, candidate 0.2597587433. |
| Sphere midpoint, log loss | fail | -0.0073989102253945 | 7 | Sphere log. N=88, baseline 0.7053932191, candidate 0.7127921293. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=88, baseline 0.2560969438, candidate 0.2597156076. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [shell angular spread above the calibration median]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=88, baseline 0.7053932191, candidate 0.7127921293. Score -0.0073989102253945. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23648

Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20648](../../question_series/browse/water_enrichment.md#phase-20648) · [Earlier phase 20648](../../question_series/browse/water_enrichment.md#phase-20648) (mixed) · Follow [23649](#phase-23649) / [23650](#phase-23650)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.014230448921271 | 24 | Cross-fitted calibration. N=556, baseline 0.2475006014, candidate 0.2332701525. |
| Evaluation Brier loss | pass | 0.01200045446655 | 36 | Evaluation. N=569, baseline 0.246939408, candidate 0.2349389535. |
| Evaluation squared angular loss | pass | 0.027729083536282 | 36 | Evaluation angular loss. N=569, baseline 0.6101364073, candidate 0.5824073237. |
| Weakest evaluation block, Brier loss | pass | 0.00094906153894947 | 36 | Four block gains 0.0009490615, 0.02329336, 0.005878842, 0.01226152. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2475006014, candidate 0.2332701525. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0009490615, 0.02329336, 0.005878842, 0.01226152. Score 0.00094906153894947. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23649 and 23650. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23649

Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23648](#phase-23648) · [Earlier phase 20649](../../question_series/browse/water_compression.md#phase-20649) (four_fail) · Follow [23651](#phase-23651)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23926184576106 | 193 | Clue absent 107/276, present 121/193; direction +1. |
| Evaluation rate difference | pass | 0.22217194570136 | 221 | Clue absent 94/260, present 129/221; direction +1. |
| Matched evaluation difference | pass | 0.22368746546189 | 481 | Matched 481/481 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21764705882353 | 221 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 107/276, present 121/193; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21764705882353. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23651. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23650

Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23648](#phase-23648) · [Earlier phase 20650](../../question_series/browse/water_sphere.md#phase-20650) (four_pass) · Follow [23652](#phase-23652)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.29248366013072 | 36 | Clue absent 12/51, present 19/36; direction +1. |
| Evaluation rate difference | pass | 0.2516339869281 | 34 | Clue absent 15/54, present 18/34; direction +1. |
| Matched evaluation difference | pass | 0.32589048378522 | 83 | Matched 83/88 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.22222222222222 | 34 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 12/51, present 19/36; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.22222222222222. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23652. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23651

Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23649](#phase-23649) · [Earlier phase 20651](../../question_series/browse/water_erasure.md#phase-20651) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0039069083634476 | 75 | Ordinary brier. N=481, baseline 0.2398528925, candidate 0.2359459841. |
| Ordinary midpoint, log loss | pass | 0.0081188563942716 | 75 | Ordinary log. N=481, baseline 0.6727687369, candidate 0.6646498805. |
| Sphere midpoint, Brier loss | pass | 0.0040658788566562 | 75 | Sphere brier. N=481, baseline 0.2398134564, candidate 0.2357475776. |
| Sphere midpoint, log loss | pass | 0.0084625396861753 | 75 | Sphere log. N=481, baseline 0.6726886823, candidate 0.6642261426. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=481, baseline 0.2398528925, candidate 0.2359459841. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=481, baseline 0.6726886823, candidate 0.6642261426. Score 0.0084625396861753. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23652

Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23650](#phase-23650) · [Earlier phase 20652](../../question_series/browse/water_overlap.md#phase-20652) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0049533411318118 | 8 | Ordinary brier. N=88, baseline 0.2225626271, candidate 0.217609286. |
| Ordinary midpoint, log loss | pass | 0.012530517791053 | 8 | Ordinary log. N=88, baseline 0.6362467734, candidate 0.6237162556. |
| Sphere midpoint, Brier loss | pass | 0.0052328552706093 | 8 | Sphere brier. N=88, baseline 0.2225777204, candidate 0.2173448651. |
| Sphere midpoint, log loss | pass | 0.013273065071143 | 8 | Sphere log. N=88, baseline 0.6362620491, candidate 0.622988984. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=88, baseline 0.2225626271, candidate 0.217609286. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=88, baseline 0.6362620491, candidate 0.622988984. Score 0.013273065071143. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23653

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20653](../../question_series/browse/water_enrichment.md#phase-20653) · [Earlier phase 20653](../../question_series/browse/water_enrichment.md#phase-20653) (mixed) · Follow [23654](#phase-23654) / [23655](#phase-23655)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 2 | Cross-fitted calibration. Scored 556 cases, minimum required support 2. |
| Evaluation Brier loss | pass | 0.011239515569282 | 6 | Evaluation. N=569, baseline 0.2418908874, candidate 0.2306513718. |
| Evaluation squared angular loss | pass | 0.022999546031348 | 6 | Evaluation angular loss. N=569, baseline 0.5995525613, candidate 0.5765530153. |
| Weakest evaluation block, Brier loss | fail | -0.00047983035029875 | 6 | Four block gains 0.02509677, -0.0004798304, 0.01435502, 0.01163758. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=569, baseline 0.2418908874, candidate 0.2306513718. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.02509677, -0.0004798304, 0.01435502, 0.01163758. Score -0.00047983035029875. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23654 and 23655. |

Ordinary decision code 66. Equivalent UAD sphere point (0.91803278688525, 0.39344262295082, -0.049180327868853).

## Phase 23654

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23653](#phase-23653) · [Earlier phase 20654](../../question_series/browse/water_compression.md#phase-20654) (mixed) · Follow [23656](#phase-23656)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.17207996311974 | 223 | Clue absent 165/321, present 153/223; direction +1. |
| Evaluation rate difference | pass | 0.21419607843137 | 250 | Clue absent 156/306, present 181/250; direction +1. |
| Matched evaluation difference | pass | 0.2169640345833 | 556 | Matched 556/556 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21019607843137 | 250 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 165/321, present 153/223; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21019607843137. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23656. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23655

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23653](#phase-23653) · [Earlier phase 20655](../../question_series/browse/water_sphere.md#phase-20655) (four_fail) · Follow [23657](#phase-23657)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16666666666667 | 6 | Clue absent 1/6, present 2/6; direction +1. |
| Evaluation rate difference | pass | 0.3 | 5 | Clue absent 4/8, present 4/5; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/13 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.1 | 5 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 1/6, present 2/6; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.1. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23657. |

Ordinary decision code 43. Equivalent UAD sphere point (0.49612403100775, 0.86821705426357, 0.0077519379844961).

## Phase 23656

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23654](#phase-23654) · [Earlier phase 20656](../../question_series/browse/water_erasure.md#phase-20656) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.016852517856055 | 97 | Ordinary brier. N=556, baseline 0.231814435, candidate 0.2149619172. |
| Ordinary midpoint, log loss | pass | 0.037294949348722 | 97 | Ordinary log. N=556, baseline 0.656033116, candidate 0.6187381666. |
| Sphere midpoint, Brier loss | pass | 0.017975432797048 | 97 | Sphere brier. N=556, baseline 0.2317602001, candidate 0.2137847673. |
| Sphere midpoint, log loss | pass | 0.040226603643479 | 97 | Sphere log. N=556, baseline 0.6559153463, candidate 0.6156887427. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=556, baseline 0.231814435, candidate 0.2149619172. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=556, baseline 0.6559153463, candidate 0.6156887427. Score 0.040226603643479. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23657

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23655](#phase-23655) · [Earlier phase 20657](../../question_series/browse/water_overlap.md#phase-20657) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 13 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 13 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 13 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 13 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 13 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 13 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23658

Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20658](../../question_series/browse/water_enrichment.md#phase-20658) · [Earlier phase 20658](../../question_series/browse/water_enrichment.md#phase-20658) (mixed) · Follow [23659](#phase-23659) / [23660](#phase-23660)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | insufficient | — | 2 | Cross-fitted calibration. Scored 556 cases, minimum required support 2. |
| Evaluation Brier loss | pass | 0.012599686670004 | 6 | Evaluation. N=569, baseline 0.2478790611, candidate 0.2352793744. |
| Evaluation squared angular loss | pass | 0.028177159258946 | 6 | Evaluation angular loss. N=569, baseline 0.6128385335, candidate 0.5846613742. |
| Weakest evaluation block, Brier loss | pass | 0.0027439780921027 | 6 | Four block gains 0.002743978, 0.02287088, 0.006170746, 0.01328579. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Insufficient — Calibration Brier loss, grouped cross-validation. Evaluation Brier loss. Evaluation. N=569, baseline 0.2478790611, candidate 0.2352793744. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.002743978, 0.02287088, 0.006170746, 0.01328579. Score 0.0027439780921027. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. Follow 23659 and 23660. |

Ordinary decision code 67. Equivalent UAD sphere point (0.86821705426357, 0.49612403100775, 0.0077519379844961).

## Phase 23659

Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23658](#phase-23658) · [Earlier phase 20659](../../question_series/browse/water_compression.md#phase-20659) (mixed) · Follow [23661](#phase-23661)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.24537948954361 | 223 | Clue absent 117/321, present 136/223; direction +1. |
| Evaluation rate difference | pass | 0.23359477124183 | 250 | Clue absent 106/306, present 145/250; direction +1. |
| Matched evaluation difference | pass | 0.23111785213465 | 556 | Matched 556/556 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.22959477124183 | 250 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 117/321, present 136/223; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.22959477124183. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23661. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23660

Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23658](#phase-23658) · [Earlier phase 20660](../../question_series/browse/water_sphere.md#phase-20660) (mixed) · Follow [23662](#phase-23662)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.33333333333333 | 6 | Clue absent 2/6, present 4/6; direction +1. |
| Evaluation rate difference | fail | 0.025 | 5 | Clue absent 3/8, present 2/5; direction +1. |
| Matched evaluation difference | insufficient | — | 0 | Matched 0/13 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.175 | 5 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Worst single label flip. Insufficient — Matched evaluation difference. Calibration rate difference. Clue absent 2/6, present 4/6; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.175. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23662. |

Ordinary decision code 33. Equivalent UAD sphere point (0.44036697247706, 0.88073394495413, -0.1743119266055).

## Phase 23661

Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23659](#phase-23659) · [Earlier phase 20661](../../question_series/browse/water_erasure.md#phase-20661) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0062973352782583 | 97 | Ordinary brier. N=556, baseline 0.237551329, candidate 0.2312539937. |
| Ordinary midpoint, log loss | pass | 0.013140533137543 | 97 | Ordinary log. N=556, baseline 0.6680788679, candidate 0.6549383348. |
| Sphere midpoint, Brier loss | pass | 0.0065539426558776 | 97 | Sphere brier. N=556, baseline 0.237502818, candidate 0.2309488753. |
| Sphere midpoint, log loss | pass | 0.013704311450515 | 97 | Sphere log. N=556, baseline 0.6679796797, candidate 0.6542753682. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=556, baseline 0.237551329, candidate 0.2312539937. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=556, baseline 0.6679796797, candidate 0.6542753682. Score 0.013704311450515. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23662

Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23660](#phase-23660) · [Earlier phase 20662](../../question_series/browse/water_overlap.md#phase-20662) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 13 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 13 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 13 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 13 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 13 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 13 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23663

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20663](../../question_series/browse/water_enrichment.md#phase-20663) · [Earlier phase 20663](../../question_series/browse/water_enrichment.md#phase-20663) (four_pass) · Follow [23664](#phase-23664) / [23665](#phase-23665)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.010115894952905 | 42 | Cross-fitted calibration. N=556, baseline 0.2466702068, candidate 0.2365543119. |
| Evaluation Brier loss | pass | 0.0073847203863019 | 61 | Evaluation. N=569, baseline 0.2395376652, candidate 0.2321529449. |
| Evaluation squared angular loss | pass | 0.019032440983275 | 61 | Evaluation angular loss. N=569, baseline 0.5969695414, candidate 0.5779371004. |
| Weakest evaluation block, Brier loss | fail | -0.0073215937964 | 61 | Four block gains 0.02167333, -0.007321594, 0.0132917, 0.00847327. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2466702068, candidate 0.2365543119. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.02167333, -0.007321594, 0.0132917, 0.00847327. Score -0.0073215937964. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23664 and 23665. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23664

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23663](#phase-23663) · [Earlier phase 20664](../../question_series/browse/water_compression.md#phase-20664) (mixed) · Follow [23666](#phase-23666)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.24325064753935 | 168 | Clue absent 114/239, present 121/168; direction +1. |
| Evaluation rate difference | pass | 0.20905322862129 | 191 | Clue absent 127/240, present 141/191; direction +1. |
| Matched evaluation difference | pass | 0.20728567297795 | 431 | Matched 431/431 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.20381762652705 | 191 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 114/239, present 121/168; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.20381762652705. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23666. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23665

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23663](#phase-23663) · [Earlier phase 20665](../../question_series/browse/water_sphere.md#phase-20665) (four_fail) · Follow [23667](#phase-23667)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.033532041728763 | 61 | Clue absent 52/88, present 34/61; direction -1. |
| Evaluation rate difference | fail | -0.24155405405405 | 64 | Clue absent 33/74, present 44/64; direction -1. |
| Matched evaluation difference | fail | -0.23174603174603 | 133 | Matched 133/138 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.25717905405405 | 64 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 52/88, present 34/61; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.25717905405405. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23667. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23666

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23664](#phase-23664) · [Earlier phase 20666](../../question_series/browse/water_erasure.md#phase-20666) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.018141309019199 | 64 | Ordinary brier. N=431, baseline 0.2279815625, candidate 0.2098402534. |
| Ordinary midpoint, log loss | pass | 0.040690302575276 | 64 | Ordinary log. N=431, baseline 0.648084737, candidate 0.6073944345. |
| Sphere midpoint, Brier loss | pass | 0.019781317473147 | 64 | Sphere brier. N=431, baseline 0.2278497556, candidate 0.2080684381. |
| Sphere midpoint, log loss | pass | 0.045173870716998 | 64 | Sphere log. N=431, baseline 0.6477955262, candidate 0.6026216555. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=431, baseline 0.2279815625, candidate 0.2098402534. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=431, baseline 0.6477955262, candidate 0.6026216555. Score 0.045173870716998. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23667

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23665](#phase-23665) · [Earlier phase 20667](../../question_series/browse/water_overlap.md#phase-20667) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00085401352369407 | 7 | Ordinary brier. N=138, baseline 0.2490255198, candidate 0.2481715063. |
| Ordinary midpoint, log loss | pass | 0.0017776604619328 | 7 | Ordinary log. N=138, baseline 0.6912927484, candidate 0.6895150879. |
| Sphere midpoint, Brier loss | pass | 0.00082963355304358 | 7 | Sphere brier. N=138, baseline 0.249025069, candidate 0.2481954355. |
| Sphere midpoint, log loss | pass | 0.0017282745661656 | 7 | Sphere log. N=138, baseline 0.6912918537, candidate 0.6895635791. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=138, baseline 0.2490255198, candidate 0.2481715063. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [six or more waters in the full shell]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=138, baseline 0.6912918537, candidate 0.6895635791. Score 0.0017282745661656. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23668

Water exchange around an ion pair · retention of at least one original water · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20668](../../question_series/browse/water_enrichment.md#phase-20668) · [Earlier phase 20668](../../question_series/browse/water_enrichment.md#phase-20668) (mixed) · Follow [23669](#phase-23669) / [23670](#phase-23670)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.01512626813372 | 42 | Cross-fitted calibration. N=556, baseline 0.2496921413, candidate 0.2345658732. |
| Evaluation Brier loss | pass | 0.013038575846728 | 61 | Evaluation. N=569, baseline 0.2492573509, candidate 0.236218775. |
| Evaluation squared angular loss | pass | 0.028940662202828 | 61 | Evaluation angular loss. N=569, baseline 0.6148235803, candidate 0.5858829181. |
| Weakest evaluation block, Brier loss | pass | 0.0032865890141673 | 61 | Four block gains 0.003286589, 0.02379195, 0.006298732, 0.0134141. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2496921413, candidate 0.2345658732. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.003286589, 0.02379195, 0.006298732, 0.0134141. Score 0.0032865890141673. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23669 and 23670. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23669

Water exchange around an ion pair · retention of at least one original water · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23668](#phase-23668) · [Earlier phase 20669](../../question_series/browse/water_compression.md#phase-20669) (mixed) · Follow [23671](#phase-23671)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25856744371389 | 168 | Clue absent 89/239, present 106/168; direction +1. |
| Evaluation rate difference | pass | 0.2603184991274 | 191 | Clue absent 77/240, present 111/191; direction +1. |
| Matched evaluation difference | pass | 0.25442819252942 | 431 | Matched 431/431 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.25508289703316 | 191 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 89/239, present 106/168; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.25508289703316. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23671. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23670

Water exchange around an ion pair · retention of at least one original water · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23668](#phase-23668) · [Earlier phase 20670](../../question_series/browse/water_sphere.md#phase-20670) (mixed) · Follow [23672](#phase-23672)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.21646795827124 | 61 | Clue absent 30/88, present 34/61; direction +1. |
| Evaluation rate difference | pass | 0.13006756756757 | 64 | Clue absent 32/74, present 36/64; direction +1. |
| Matched evaluation difference | pass | 0.13197278911565 | 133 | Matched 133/138 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.11444256756757 | 64 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 30/88, present 34/61; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.11444256756757. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23672. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23671

Water exchange around an ion pair · retention of at least one original water · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23669](#phase-23669) · [Earlier phase 20671](../../question_series/browse/water_erasure.md#phase-20671) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0078110087225 | 64 | Ordinary brier. N=431, baseline 0.2356807775, candidate 0.2278697688. |
| Ordinary midpoint, log loss | pass | 0.016440105165631 | 64 | Ordinary log. N=431, baseline 0.6643426344, candidate 0.6479025292. |
| Sphere midpoint, Brier loss | pass | 0.0082544224664892 | 64 | Sphere brier. N=431, baseline 0.2356155325, candidate 0.22736111. |
| Sphere midpoint, log loss | pass | 0.017428611876938 | 64 | Sphere log. N=431, baseline 0.6642095135, candidate 0.6467809016. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=431, baseline 0.2356807775, candidate 0.2278697688. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=431, baseline 0.6642095135, candidate 0.6467809016. Score 0.017428611876938. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23672

Water exchange around an ion pair · retention of at least one original water · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23670](#phase-23670) · [Earlier phase 20672](../../question_series/browse/water_overlap.md#phase-20672) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 138 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 138 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 138 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 138 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 138 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 138 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).
