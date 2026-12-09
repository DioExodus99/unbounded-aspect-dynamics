# Water exchange around an ion pair · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 23673

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20673](../../question_series/browse/water_enrichment.md#phase-20673) · [Earlier phase 20673](../../question_series/browse/water_enrichment.md#phase-20673) (four_fail) · Follow [23674](#phase-23674) / [23675](#phase-23675)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0023217807465032 | 78 | Cross-fitted calibration. N=556, baseline 0.2200543509, candidate 0.2177325701. |
| Evaluation Brier loss | pass | 0.0014783345462134 | 114 | Evaluation. N=569, baseline 0.2201718326, candidate 0.2186934981. |
| Evaluation squared angular loss | pass | 0.0053267469447364 | 114 | Evaluation angular loss. N=569, baseline 0.5485052808, candidate 0.5431785338. |
| Weakest evaluation block, Brier loss | fail | -0.0031849401903202 | 109 | Four block gains 0.009182161, 0.001120528, -0.00318494, 0.0001522438. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2200543509, candidate 0.2177325701. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [positive mean water projection toward the chloride]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.009182161, 0.001120528, -0.00318494, 0.0001522438. Score -0.0031849401903202. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23674 and 23675. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23674

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23673](#phase-23673) · [Earlier phase 20674](../../question_series/browse/water_compression.md#phase-20674) (four_fail) · Follow [23676](#phase-23676)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0238903217049 | 139 | Clue absent 69/159, present 57/139; direction -1. |
| Evaluation rate difference | fail | -0.12251892046266 | 141 | Clue absent 61/149, present 75/141; direction -1. |
| Matched evaluation difference | fail | -0.11921932993107 | 290 | Matched 290/290 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.12961111904422 | 141 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 69/159, present 57/139; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [positive mean water projection toward the chloride], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.12961111904422. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23676. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23675

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23673](#phase-23673) · [Earlier phase 20675](../../question_series/browse/water_sphere.md#phase-20675) (four_pass) · Follow [23677](#phase-23677)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.15460526315789 | 114 | Clue absent 99/144, present 96/114; direction +1. |
| Evaluation rate difference | pass | 0.13851316468766 | 130 | Clue absent 102/149, present 107/130; direction +1. |
| Matched evaluation difference | pass | 0.13627737680438 | 273 | Matched 273/279 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13082085699535 | 130 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 99/144, present 96/114; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [positive mean water projection toward the chloride], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13082085699535. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23677. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23676

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23674](#phase-23674) · [Earlier phase 20676](../../question_series/browse/water_erasure.md#phase-20676) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00055369892677026 | 139 | Ordinary brier. N=290, baseline 0.2519112167, candidate 0.2513575178. |
| Ordinary midpoint, log loss | pass | 0.0011252504201761 | 139 | Ordinary log. N=290, baseline 0.6970751845, candidate 0.6959499341. |
| Sphere midpoint, Brier loss | pass | 0.00055135288117653 | 139 | Sphere brier. N=290, baseline 0.251911855, candidate 0.2513605022. |
| Sphere midpoint, log loss | pass | 0.0011204184727648 | 139 | Sphere log. N=290, baseline 0.6970764989, candidate 0.6959560805. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=290, baseline 0.2519112167, candidate 0.2513575178. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [shell angular spread above the calibration median]. Third clue [positive mean water projection toward the chloride]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=290, baseline 0.6970764989, candidate 0.6959560805. Score 0.0011204184727648. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23677

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23675](#phase-23675) · [Earlier phase 20677](../../question_series/browse/water_overlap.md#phase-20677) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0021352175715731 | 36 | Ordinary brier. N=279, baseline 0.184180687, candidate 0.1820454695. |
| Ordinary midpoint, log loss | pass | 0.0058571951475188 | 36 | Ordinary log. N=279, baseline 0.5530605352, candidate 0.54720334. |
| Sphere midpoint, Brier loss | pass | 0.0021371217138956 | 36 | Sphere brier. N=279, baseline 0.1841668475, candidate 0.1820297257. |
| Sphere midpoint, log loss | pass | 0.0059315573817129 | 36 | Sphere log. N=279, baseline 0.5530021966, candidate 0.5470706393. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=279, baseline 0.184180687, candidate 0.1820454695. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [positive mean water projection toward the chloride]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=279, baseline 0.5530021966, candidate 0.5470706393. Score 0.0059315573817129. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23678

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20678](../../question_series/browse/water_enrichment.md#phase-20678) · [Earlier phase 20678](../../question_series/browse/water_enrichment.md#phase-20678) (mixed) · Follow [23679](#phase-23679) / [23680](#phase-23680)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0074810795695753 | 78 | Cross-fitted calibration. N=556, baseline 0.2497242021, candidate 0.2422431225. |
| Evaluation Brier loss | pass | 0.0013781882688405 | 114 | Evaluation. N=569, baseline 0.2483910083, candidate 0.2470128201. |
| Evaluation squared angular loss | pass | 0.0064910533686287 | 114 | Evaluation angular loss. N=569, baseline 0.6134224145, candidate 0.6069313611. |
| Weakest evaluation block, Brier loss | fail | -0.0045634899054472 | 109 | Four block gains -0.00456349, 0.002866584, 0.00817779, -0.0008533608. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2497242021, candidate 0.2422431225. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [positive mean water projection toward the chloride]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.00456349, 0.002866584, 0.00817779, -0.0008533608. Score -0.0045634899054472. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23679 and 23680. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23679

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23678](#phase-23678) · [Earlier phase 20679](../../question_series/browse/water_compression.md#phase-20679) (four_fail) · Follow [23681](#phase-23681)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.024704764490295 | 139 | Clue absent 75/159, present 69/139; direction +1. |
| Evaluation rate difference | fail | -0.14127278785282 | 141 | Clue absent 76/149, present 52/141; direction +1. |
| Matched evaluation difference | fail | -0.1425201318929 | 290 | Matched 290/290 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.14836498643439 | 141 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 75/159, present 69/139; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [positive mean water projection toward the chloride], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.14836498643439. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23681. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23680

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23678](#phase-23678) · [Earlier phase 20680](../../question_series/browse/water_sphere.md#phase-20680) (mixed) · Follow [23682](#phase-23682)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25438596491228 | 114 | Clue absent 48/144, present 67/114; direction +1. |
| Evaluation rate difference | pass | 0.16360351058338 | 130 | Clue absent 57/149, present 71/130; direction +1. |
| Matched evaluation difference | pass | 0.15025008987335 | 273 | Matched 273/279 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.15591120289107 | 130 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 48/144, present 67/114; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [positive mean water projection toward the chloride], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.15591120289107. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23682. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23681

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23679](#phase-23679) · [Earlier phase 20681](../../question_series/browse/water_erasure.md#phase-20681) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00092243510865253 | 139 | Ordinary brier. N=290, baseline 0.2492457691, candidate 0.248323334. |
| Ordinary midpoint, log loss | pass | 0.0018465548543684 | 139 | Ordinary log. N=290, baseline 0.6916392156, candidate 0.6897926607. |
| Sphere midpoint, Brier loss | pass | 0.00092239234660382 | 139 | Sphere brier. N=290, baseline 0.2492457145, candidate 0.2483233222. |
| Sphere midpoint, log loss | pass | 0.0018464694694813 | 139 | Sphere log. N=290, baseline 0.6916391065, candidate 0.6897926371. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=290, baseline 0.2492457691, candidate 0.248323334. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [shell angular spread above the calibration median]. Third clue [positive mean water projection toward the chloride]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=290, baseline 0.6916391065, candidate 0.6897926371. Score 0.0018464694694813. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23682

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23680](#phase-23680) · [Earlier phase 20682](../../question_series/browse/water_overlap.md#phase-20682) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0046162093063369 | 36 | Ordinary brier. N=279, baseline 0.2420829803, candidate 0.237466771. |
| Ordinary midpoint, log loss | pass | 0.0093470431312269 | 36 | Ordinary log. N=279, baseline 0.6771775248, candidate 0.6678304816. |
| Sphere midpoint, Brier loss | pass | 0.0046892150092817 | 36 | Sphere brier. N=279, baseline 0.2420727445, candidate 0.2373835295. |
| Sphere midpoint, log loss | pass | 0.0094987470501204 | 36 | Sphere log. N=279, baseline 0.6771564671, candidate 0.6676577201. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=279, baseline 0.2420829803, candidate 0.237466771. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [positive mean water projection toward the chloride]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=279, baseline 0.6771564671, candidate 0.6676577201. Score 0.0094987470501204. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23683

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20683](../../question_series/browse/water_enrichment.md#phase-20683) · [Earlier phase 20683](../../question_series/browse/water_enrichment.md#phase-20683) (four_fail) · Follow [23684](#phase-23684) / [23685](#phase-23685)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0070616106111676 | 80 | Cross-fitted calibration. N=556, baseline 0.2456339435, candidate 0.2385723328. |
| Evaluation Brier loss | pass | 0.0082741168883612 | 116 | Evaluation. N=569, baseline 0.2344366639, candidate 0.226162547. |
| Evaluation squared angular loss | pass | 0.019996850432728 | 116 | Evaluation angular loss. N=569, baseline 0.5874761944, candidate 0.567479344. |
| Weakest evaluation block, Brier loss | pass | 0.003509689006893 | 109 | Four block gains 0.003635305, 0.01260765, 0.01365503, 0.003509689. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2456339435, candidate 0.2385723328. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.003635305, 0.01260765, 0.01365503, 0.003509689. Score 0.003509689006893. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23684 and 23685. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23684

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23683](#phase-23683) · [Earlier phase 20684](../../question_series/browse/water_compression.md#phase-20684) (four_fail) · Follow [23686](#phase-23686)

**Conclusion** · Supported — Calibration rate difference, Matched evaluation difference. Failed — Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10239651416122 | 119 | Clue absent 72/119, present 95/189; direction -1. |
| Evaluation rate difference | fail | 0.047741867565007 | 118 | Clue absent 65/118, present 81/161; direction -1. |
| Matched evaluation difference | pass | 0.12624029865409 | 279 | Matched 279/279 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.03926729129382 | 118 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Matched evaluation difference. Failed — Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 72/119, present 95/189; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.03926729129382. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23686. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 23685

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23683](#phase-23683) · [Earlier phase 20685](../../question_series/browse/water_sphere.md#phase-20685) (mixed) · Follow [23687](#phase-23687)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25966562173459 | 116 | Clue absent 56/116, present 98/132; direction +1. |
| Evaluation rate difference | pass | 0.25384615384615 | 130 | Clue absent 71/130, present 128/160; direction +1. |
| Matched evaluation difference | pass | 0.21994149533157 | 290 | Matched 290/290 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.24615384615385 | 130 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 56/116, present 98/132; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.24615384615385. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23687. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23686

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23684](#phase-23684) · [Earlier phase 20686](../../question_series/browse/water_erasure.md#phase-20686) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0025561065703625 | 57 | Ordinary brier. N=279, baseline 0.2493244701, candidate 0.2467683636. |
| Ordinary midpoint, log loss | pass | 0.0051434537672989 | 57 | Ordinary log. N=279, baseline 0.6918002272, candidate 0.6866567734. |
| Sphere midpoint, Brier loss | pass | 0.0025604374373194 | 57 | Sphere brier. N=279, baseline 0.2493275885, candidate 0.2467671511. |
| Sphere midpoint, log loss | pass | 0.0051522636334511 | 57 | Sphere log. N=279, baseline 0.691806585, candidate 0.6866543214. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=279, baseline 0.2493244701, candidate 0.2467683636. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [shell angular spread above the calibration median]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=279, baseline 0.691806585, candidate 0.6866543214. Score 0.0051522636334511. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23687

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23685](#phase-23685) · [Earlier phase 20687](../../question_series/browse/water_overlap.md#phase-20687) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0017331244833696 | 45 | Ordinary brier. N=290, baseline 0.2072769381, candidate 0.2055438136. |
| Ordinary midpoint, log loss | pass | 0.0047423707070858 | 45 | Ordinary log. N=290, baseline 0.6046260036, candidate 0.5998836329. |
| Sphere midpoint, Brier loss | pass | 0.0020929587245083 | 45 | Sphere brier. N=290, baseline 0.2070803825, candidate 0.2049874238. |
| Sphere midpoint, log loss | pass | 0.0057157518441673 | 45 | Sphere log. N=290, baseline 0.6041726494, candidate 0.5984568976. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=290, baseline 0.2072769381, candidate 0.2055438136. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [shell angular spread above the calibration median]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=290, baseline 0.6041726494, candidate 0.5984568976. Score 0.0057157518441673. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23688

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20688](../../question_series/browse/water_enrichment.md#phase-20688) · [Earlier phase 20688](../../question_series/browse/water_enrichment.md#phase-20688) (four_fail) · Follow [23689](#phase-23689) / [23690](#phase-23690)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0086649580818694 | 80 | Cross-fitted calibration. N=556, baseline 0.250047651, candidate 0.2413826929. |
| Evaluation Brier loss | pass | 0.0085234973034461 | 116 | Evaluation. N=569, baseline 0.247359318, candidate 0.2388358207. |
| Evaluation squared angular loss | pass | 0.019610834976337 | 116 | Evaluation angular loss. N=569, baseline 0.6113798943, candidate 0.5917690594. |
| Weakest evaluation block, Brier loss | pass | 0.0010628422678217 | 109 | Four block gains 0.02667464, 0.001062842, 0.01003521, 0.003343404. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.250047651, candidate 0.2413826929. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02667464, 0.001062842, 0.01003521, 0.003343404. Score 0.0010628422678217. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23689 and 23690. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23689

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23688](#phase-23688) · [Earlier phase 20689](../../question_series/browse/water_compression.md#phase-20689) (four_fail) · Follow [23691](#phase-23691)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.18331777155307 | 119 | Clue absent 38/119, present 95/189; direction +1. |
| Evaluation rate difference | fail | 0.057374460469523 | 118 | Clue absent 46/118, present 72/161; direction +1. |
| Matched evaluation difference | fail | 0.094072764187707 | 279 | Matched 279/279 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.048899884198337 | 118 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 38/119, present 95/189; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.048899884198337. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23691. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23690

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23688](#phase-23688) · [Earlier phase 20690](../../question_series/browse/water_sphere.md#phase-20690) (mixed) · Follow [23692](#phase-23692)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.22570532915361 | 116 | Clue absent 45/116, present 81/132; direction +1. |
| Evaluation rate difference | pass | 0.29086538461538 | 130 | Clue absent 41/130, present 97/160; direction +1. |
| Matched evaluation difference | pass | 0.26220672527838 | 290 | Matched 290/290 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.28317307692308 | 130 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 45/116, present 81/132; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.28317307692308. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23692. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23691

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23689](#phase-23689) · [Earlier phase 20691](../../question_series/browse/water_erasure.md#phase-20691) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0018007751494049 | 23 | Ordinary brier. N=279, baseline 0.2435679239, candidate 0.245368699. |
| Ordinary midpoint, log loss | fail | -0.00375197343922 | 23 | Ordinary log. N=279, baseline 0.6802043931, candidate 0.6839563665. |
| Sphere midpoint, Brier loss | fail | -0.0018408781420255 | 23 | Sphere brier. N=279, baseline 0.2435756276, candidate 0.2454165058. |
| Sphere midpoint, log loss | fail | -0.003839158080432 | 23 | Sphere log. N=279, baseline 0.6802210428, candidate 0.6840602009. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=279, baseline 0.2435679239, candidate 0.245368699. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=279, baseline 0.6802210428, candidate 0.6840602009. Score -0.003839158080432. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23692

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23690](#phase-23690) · [Earlier phase 20692](../../question_series/browse/water_overlap.md#phase-20692) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00036547475283369 | 27 | Ordinary brier. N=290, baseline 0.2375911317, candidate 0.2379566065. |
| Ordinary midpoint, log loss | fail | -0.00069265976075339 | 27 | Ordinary log. N=290, baseline 0.6682415211, candidate 0.6689341808. |
| Sphere midpoint, Brier loss | fail | -0.00034491477563398 | 27 | Sphere brier. N=290, baseline 0.2375294987, candidate 0.2378744135. |
| Sphere midpoint, log loss | fail | -0.00064938697077721 | 27 | Sphere log. N=290, baseline 0.6681167821, candidate 0.668766169. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=290, baseline 0.2375911317, candidate 0.2379566065. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=290, baseline 0.6681167821, candidate 0.668766169. Score -0.00064938697077721. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23693

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20693](../../question_series/browse/water_enrichment.md#phase-20693) · [Earlier phase 20693](../../question_series/browse/water_enrichment.md#phase-20693) (four_fail) · Follow [23694](#phase-23694) / [23695](#phase-23695)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00099454886657924 | 75 | Cross-fitted calibration. N=556, baseline 0.2383406738, candidate 0.2373461249. |
| Evaluation Brier loss | pass | 0.0018986603675909 | 107 | Evaluation. N=569, baseline 0.2451719813, candidate 0.2432733209. |
| Evaluation squared angular loss | pass | 0.0035226162159898 | 107 | Evaluation angular loss. N=569, baseline 0.6016633125, candidate 0.5981406962. |
| Weakest evaluation block, Brier loss | pass | 0.00091365996112761 | 107 | Four block gains 0.00091366, 0.001211288, 0.00356624, 0.002047598. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2383406738, candidate 0.2373461249. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.00091366, 0.001211288, 0.00356624, 0.002047598. Score 0.00091365996112761. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23694 and 23695. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23694

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23693](#phase-23693) · [Earlier phase 20694](../../question_series/browse/water_compression.md#phase-20694) (four_fail) · Follow [23696](#phase-23696)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference, Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.038830268314742 | 107 | Clue absent 49/107, present 77/155; direction +1. |
| Evaluation rate difference | pass | 0.11436066848037 | 124 | Clue absent 65/124, present 106/166; direction +1. |
| Matched evaluation difference | fail | 0.097050308987599 | 285 | Matched 285/290 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.10629615235134 | 124 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference, Matched evaluation difference. Calibration rate difference. Clue absent 49/107, present 77/155; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.10629615235134. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23696. |

Ordinary decision code 10. Equivalent UAD sphere point (0.24242424242424, 0.24242424242424, -0.93939393939394).

## Phase 23695

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23693](#phase-23693) · [Earlier phase 20695](../../question_series/browse/water_sphere.md#phase-20695) (mixed) · Follow [23697](#phase-23697)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.081607680722892 | 128 | Clue absent 79/128, present 116/166; direction +1. |
| Evaluation rate difference | fail | 0.091935483870968 | 124 | Clue absent 71/124, present 103/155; direction +1. |
| Matched evaluation difference | fail | 0.082800088261253 | 279 | Matched 279/279 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.083870967741935 | 124 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 79/128, present 116/166; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.083870967741935. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23697. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23696

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23694](#phase-23694) · [Earlier phase 20696](../../question_series/browse/water_erasure.md#phase-20696) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00090747831351035 | 107 | Ordinary brier. N=290, baseline 0.2528539122, candidate 0.2537613906. |
| Ordinary midpoint, log loss | fail | -0.0018151332818598 | 107 | Ordinary log. N=290, baseline 0.6988586167, candidate 0.70067375. |
| Sphere midpoint, Brier loss | fail | -0.00090687648351306 | 107 | Sphere brier. N=290, baseline 0.2528545148, candidate 0.2537613913. |
| Sphere midpoint, log loss | fail | -0.0018139266934069 | 107 | Sphere log. N=290, baseline 0.6988598247, candidate 0.7006737513. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=290, baseline 0.2528539122, candidate 0.2537613906. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [shell angular spread above the calibration median]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=290, baseline 0.6988598247, candidate 0.7006737513. Score -0.0018139266934069. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23697

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23695](#phase-23695) · [Earlier phase 20697](../../question_series/browse/water_overlap.md#phase-20697) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0014568177016599 | 128 | Ordinary brier. N=279, baseline 0.2347482424, candidate 0.2362050601. |
| Ordinary midpoint, log loss | fail | -0.003252905262129 | 128 | Ordinary log. N=279, baseline 0.6623341982, candidate 0.6655871035. |
| Sphere midpoint, Brier loss | fail | -0.0014574665613627 | 128 | Sphere brier. N=279, baseline 0.2347601747, candidate 0.2362176413. |
| Sphere midpoint, log loss | fail | -0.0032553280259403 | 128 | Sphere log. N=279, baseline 0.6623603651, candidate 0.6656156931. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=279, baseline 0.2347482424, candidate 0.2362050601. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [shell angular spread above the calibration median]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=279, baseline 0.6623603651, candidate 0.6656156931. Score -0.0032553280259403. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23698

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20698](../../question_series/browse/water_enrichment.md#phase-20698) · [Earlier phase 20698](../../question_series/browse/water_enrichment.md#phase-20698) (mixed) · Follow [23699](#phase-23699) / [23700](#phase-23700)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.011351694546476 | 75 | Cross-fitted calibration. N=556, baseline 0.2489807301, candidate 0.2376290356. |
| Evaluation Brier loss | pass | 0.012597733108687 | 107 | Evaluation. N=569, baseline 0.2495380287, candidate 0.2369402956. |
| Evaluation squared angular loss | pass | 0.026461900680685 | 107 | Evaluation angular loss. N=569, baseline 0.6152657706, candidate 0.58880387. |
| Weakest evaluation block, Brier loss | pass | 0.0067450460633737 | 107 | Four block gains 0.02544407, 0.01150896, 0.0110286, 0.006745046. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2489807301, candidate 0.2376290356. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02544407, 0.01150896, 0.0110286, 0.006745046. Score 0.0067450460633737. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23699 and 23700. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23699

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23698](#phase-23698) · [Earlier phase 20699](../../question_series/browse/water_compression.md#phase-20699) (four_fail) · Follow [23701](#phase-23701)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.083328308712692 | 107 | Clue absent 47/107, present 81/155; direction +1. |
| Evaluation rate difference | fail | 0.030509133307423 | 124 | Clue absent 50/124, present 72/166; direction +1. |
| Matched evaluation difference | fail | 0.0073302641947659 | 285 | Matched 285/290 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.022444617178391 | 124 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 47/107, present 81/155; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.022444617178391. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23701. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23700

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23698](#phase-23698) · [Earlier phase 20700](../../question_series/browse/water_sphere.md#phase-20700) (mixed) · Follow [23702](#phase-23702)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.29103915662651 | 128 | Clue absent 36/128, present 95/166; direction +1. |
| Evaluation rate difference | pass | 0.32741935483871 | 124 | Clue absent 37/124, present 97/155; direction +1. |
| Matched evaluation difference | pass | 0.30974183583407 | 279 | Matched 279/279 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.31935483870968 | 124 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 36/128, present 95/166; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.31935483870968. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23702. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23701

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23699](#phase-23699) · [Earlier phase 20701](../../question_series/browse/water_erasure.md#phase-20701) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00035085926533848 | 107 | Ordinary brier. N=290, baseline 0.2480212113, candidate 0.247670352. |
| Ordinary midpoint, log loss | pass | 0.00069652998765579 | 107 | Ordinary log. N=290, baseline 0.6891823033, candidate 0.6884857733. |
| Sphere midpoint, Brier loss | pass | 0.00034915183047951 | 107 | Sphere brier. N=290, baseline 0.2480192357, candidate 0.2476700839. |
| Sphere midpoint, log loss | pass | 0.00069309288832109 | 107 | Sphere log. N=290, baseline 0.6891783291, candidate 0.6884852362. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=290, baseline 0.2480212113, candidate 0.247670352. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [shell angular spread above the calibration median]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=290, baseline 0.6891783291, candidate 0.6884852362. Score 0.00069309288832109. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23702

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23700](#phase-23700) · [Earlier phase 20702](../../question_series/browse/water_overlap.md#phase-20702) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00019973280215543 | 36 | Ordinary brier. N=279, baseline 0.2326800793, candidate 0.2328798121. |
| Ordinary midpoint, log loss | fail | -0.00046599454684282 | 36 | Ordinary log. N=279, baseline 0.6578918612, candidate 0.6583578557. |
| Sphere midpoint, Brier loss | fail | -0.00022007128614668 | 36 | Sphere brier. N=279, baseline 0.2325560378, candidate 0.2327761091. |
| Sphere midpoint, log loss | fail | -0.00051246379190673 | 36 | Sphere log. N=279, baseline 0.657625238, candidate 0.6581377018. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=279, baseline 0.2326800793, candidate 0.2328798121. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=279, baseline 0.657625238, candidate 0.6581377018. Score -0.00051246379190673. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23703

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20703](../../question_series/browse/water_enrichment.md#phase-20703) · [Earlier phase 20703](../../question_series/browse/water_enrichment.md#phase-20703) (four_pass) · Follow [23704](#phase-23704) / [23705](#phase-23705)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0021424525530412 | 42 | Cross-fitted calibration. N=556, baseline 0.2484818379, candidate 0.2463393854. |
| Evaluation Brier loss | pass | 0.0013476233629918 | 68 | Evaluation. N=569, baseline 0.2390316579, candidate 0.2376840346. |
| Evaluation squared angular loss | pass | 0.0034980959855258 | 68 | Evaluation angular loss. N=569, baseline 0.5960560507, candidate 0.5925579547. |
| Weakest evaluation block, Brier loss | fail | -0.0047075188724242 | 68 | Four block gains 0.005499594, -0.004707519, 0.00712167, 0.0006528514. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2484818379, candidate 0.2463393854. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [six or more waters in the full shell]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.005499594, -0.004707519, 0.00712167, 0.0006528514. Score -0.0047075188724242. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23704 and 23705. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23704

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23703](#phase-23703) · [Earlier phase 20704](../../question_series/browse/water_compression.md#phase-20704) (four_fail) · Follow [23706](#phase-23706)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13976774499348 | 87 | Clue absent 43/87, present 123/194; direction +1. |
| Evaluation rate difference | pass | 0.14191437142078 | 95 | Clue absent 51/95, present 131/193; direction +1. |
| Matched evaluation difference | pass | 0.12726241427319 | 288 | Matched 288/288 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13138805563131 | 95 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 43/87, present 123/194; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [six or more waters in the full shell], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13138805563131. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23706. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23705

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23703](#phase-23703) · [Earlier phase 20705](../../question_series/browse/water_sphere.md#phase-20705) (mixed) · Follow [23707](#phase-23707)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.071753339016766 | 68 | Clue absent 42/68, present 113/207; direction -1. |
| Evaluation rate difference | fail | -0.025440451021846 | 66 | Clue absent 37/66, present 126/215; direction -1. |
| Matched evaluation difference | fail | -0.012806473829201 | 281 | Matched 281/281 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.040591966173362 | 66 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 42/68, present 113/207; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [six or more waters in the full shell], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.040591966173362. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23707. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23706

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23704](#phase-23704) · [Earlier phase 20706](../../question_series/browse/water_erasure.md#phase-20706) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0011069933127414 | 33 | Ordinary brier. N=288, baseline 0.2311460387, candidate 0.2300390454. |
| Ordinary midpoint, log loss | pass | 0.0023217528107716 | 33 | Ordinary log. N=288, baseline 0.6549505485, candidate 0.6526287957. |
| Sphere midpoint, Brier loss | pass | 0.0011192834392615 | 33 | Sphere brier. N=288, baseline 0.2311370507, candidate 0.2300177673. |
| Sphere midpoint, log loss | pass | 0.0023481612023322 | 33 | Sphere log. N=288, baseline 0.654931557, candidate 0.6525833958. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=288, baseline 0.2311460387, candidate 0.2300390454. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [six or more waters in the full shell]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=288, baseline 0.654931557, candidate 0.6525833958. Score 0.0023481612023322. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23707

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23705](#phase-23705) · [Earlier phase 20707](../../question_series/browse/water_overlap.md#phase-20707) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0022289586737974 | 68 | Ordinary brier. N=281, baseline 0.244430288, candidate 0.2422013293. |
| Ordinary midpoint, log loss | pass | 0.0045334123939049 | 68 | Ordinary log. N=281, baseline 0.6819839388, candidate 0.6774505264. |
| Sphere midpoint, Brier loss | pass | 0.0022310553167376 | 68 | Sphere brier. N=281, baseline 0.2444316233, candidate 0.2422005679. |
| Sphere midpoint, log loss | pass | 0.0045377811794979 | 68 | Sphere log. N=281, baseline 0.681986716, candidate 0.6774489348. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=281, baseline 0.244430288, candidate 0.2422013293. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least two current cone waters]. Third clue [six or more waters in the full shell]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=281, baseline 0.681986716, candidate 0.6774489348. Score 0.0045377811794979. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23708

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20708](../../question_series/browse/water_enrichment.md#phase-20708) · [Earlier phase 20708](../../question_series/browse/water_enrichment.md#phase-20708) (four_fail) · Follow [23709](#phase-23709) / [23710](#phase-23710)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0067779119851367 | 75 | Cross-fitted calibration. N=556, baseline 0.2492145218, candidate 0.2424366098. |
| Evaluation Brier loss | pass | 0.0085658079874171 | 109 | Evaluation. N=569, baseline 0.2472171126, candidate 0.2386513046. |
| Evaluation squared angular loss | pass | 0.018921504779443 | 109 | Evaluation angular loss. N=569, baseline 0.6115540256, candidate 0.5926325208. |
| Weakest evaluation block, Brier loss | pass | 0.0027974909377933 | 109 | Four block gains 0.02429175, 0.002797491, 0.009693082, 0.003546159. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2492145218, candidate 0.2424366098. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02429175, 0.002797491, 0.009693082, 0.003546159. Score 0.0027974909377933. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23709 and 23710. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23709

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23708](#phase-23708) · [Earlier phase 20709](../../question_series/browse/water_compression.md#phase-20709) (four_fail) · Follow [23711](#phase-23711)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.21653865847414 | 126 | Clue absent 41/126, present 84/155; direction +1. |
| Evaluation rate difference | pass | 0.27401226993865 | 125 | Clue absent 34/125, present 89/163; direction +1. |
| Matched evaluation difference | pass | 0.23590383194042 | 288 | Matched 288/288 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.26601226993865 | 125 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 41/126, present 84/155; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.26601226993865. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23711. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23710

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23708](#phase-23708) · [Earlier phase 20710](../../question_series/browse/water_sphere.md#phase-20710) (mixed) · Follow [23712](#phase-23712)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16889576655245 | 109 | Clue absent 42/109, present 92/166; direction +1. |
| Evaluation rate difference | fail | 0.075434804980961 | 123 | Clue absent 53/123, present 80/158; direction +1. |
| Matched evaluation difference | fail | 0.085522112070635 | 281 | Matched 281/281 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.067304723680148 | 123 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 42/109, present 92/166; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.067304723680148. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23712. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23711

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23709](#phase-23709) · [Earlier phase 20711](../../question_series/browse/water_erasure.md#phase-20711) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0014067678119339 | 26 | Ordinary brier. N=288, baseline 0.2334399047, candidate 0.2348466725. |
| Ordinary midpoint, log loss | fail | -0.0028058661158673 | 26 | Ordinary log. N=288, baseline 0.6595225272, candidate 0.6623283933. |
| Sphere midpoint, Brier loss | fail | -0.0014026525072879 | 26 | Sphere brier. N=288, baseline 0.2333578562, candidate 0.2347605087. |
| Sphere midpoint, log loss | fail | -0.0027967792960292 | 26 | Sphere log. N=288, baseline 0.659349139, candidate 0.6621459183. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=288, baseline 0.2334399047, candidate 0.2348466725. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=288, baseline 0.659349139, candidate 0.6621459183. Score -0.0027967792960292. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23712

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23710](#phase-23710) · [Earlier phase 20712](../../question_series/browse/water_overlap.md#phase-20712) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00044418447375913 | 33 | Ordinary brier. N=281, baseline 0.2480171724, candidate 0.247572988. |
| Ordinary midpoint, log loss | pass | 0.00089349180446407 | 33 | Ordinary log. N=281, baseline 0.6891688868, candidate 0.688275395. |
| Sphere midpoint, Brier loss | pass | 0.00043221217388528 | 33 | Sphere brier. N=281, baseline 0.2480162415, candidate 0.2475840294. |
| Sphere midpoint, log loss | pass | 0.00086852197625487 | 33 | Sphere log. N=281, baseline 0.6891669731, candidate 0.6882984511. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=281, baseline 0.2480171724, candidate 0.247572988. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=281, baseline 0.6891669731, candidate 0.6882984511. Score 0.00086852197625487. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23713

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20713](../../question_series/browse/water_enrichment.md#phase-20713) · [Earlier phase 20713](../../question_series/browse/water_enrichment.md#phase-20713) (mixed) · Follow [23714](#phase-23714) / [23715](#phase-23715)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.009457654709322 | 67 | Cross-fitted calibration. N=556, baseline 0.2468331719, candidate 0.2373755172. |
| Evaluation Brier loss | pass | 0.01551485320965 | 95 | Evaluation. N=569, baseline 0.2405952024, candidate 0.2250803492. |
| Evaluation squared angular loss | pass | 0.033395054524953 | 95 | Evaluation angular loss. N=569, baseline 0.5984070697, candidate 0.5650120152. |
| Weakest evaluation block, Brier loss | pass | 0.010232452321753 | 95 | Four block gains 0.02477083, 0.01023245, 0.01728038, 0.01360192. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2468331719, candidate 0.2373755172. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02477083, 0.01023245, 0.01728038, 0.01360192. Score 0.010232452321753. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23714 and 23715. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23714

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23713](#phase-23713) · [Earlier phase 20714](../../question_series/browse/water_compression.md#phase-20714) (incomplete) · Follow [23716](#phase-23716)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.015384615384615 | 95 | Clue absent 72/117, present 57/95; direction -1. |
| Evaluation rate difference | fail | -0.056198187777135 | 91 | Clue absent 65/114, present 57/91; direction -1. |
| Matched evaluation difference | fail | -0.064407359050216 | 205 | Matched 205/205 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.067187198766146 | 91 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 72/117, present 57/95; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.067187198766146. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23716. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23715

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23713](#phase-23713) · [Earlier phase 20715](../../question_series/browse/water_sphere.md#phase-20715) (mixed) · Follow [23717](#phase-23717)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.28372423596304 | 134 | Clue absent 94/210, present 98/134; direction +1. |
| Evaluation rate difference | pass | 0.30548780487805 | 164 | Clue absent 95/200, present 128/164; direction +1. |
| Matched evaluation difference | pass | 0.30930770016136 | 364 | Matched 364/364 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.29939024390244 | 164 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 94/210, present 98/134; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.29939024390244. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23717. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23716

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23714](#phase-23714) · [Earlier phase 20716](../../question_series/browse/water_erasure.md#phase-20716) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.001315683854474 | 70 | Ordinary brier. N=205, baseline 0.2413407058, candidate 0.240025022. |
| Ordinary midpoint, log loss | pass | 0.0027636775021146 | 70 | Ordinary log. N=205, baseline 0.6757546511, candidate 0.6729909736. |
| Sphere midpoint, Brier loss | pass | 0.0013165968442559 | 70 | Sphere brier. N=205, baseline 0.2413407265, candidate 0.2400241297. |
| Sphere midpoint, log loss | pass | 0.002765624782327 | 70 | Sphere log. N=205, baseline 0.6757546959, candidate 0.6729890711. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=205, baseline 0.2413407058, candidate 0.240025022. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=205, baseline 0.6757546959, candidate 0.6729890711. Score 0.002765624782327. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23717

Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23715](#phase-23715) · [Earlier phase 20717](../../question_series/browse/water_overlap.md#phase-20717) (four_fail)

**Conclusion** · Supported — Ordinary midpoint, log loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss, Sphere midpoint, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00042588458028753 | 59 | Ordinary brier. N=364, baseline 0.2230564439, candidate 0.2234823285. |
| Ordinary midpoint, log loss | pass | 2.0315687447425e-05 | 59 | Ordinary log. N=364, baseline 0.6379660941, candidate 0.6379457784. |
| Sphere midpoint, Brier loss | fail | -4.6033382806121e-05 | 59 | Sphere brier. N=364, baseline 0.2227671053, candidate 0.2228131386. |
| Sphere midpoint, log loss | pass | 0.0010122550260668 | 59 | Sphere log. N=364, baseline 0.6373341919, candidate 0.6363219368. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, log loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss, Sphere midpoint, Brier loss. Ordinary midpoint, Brier loss. Ordinary brier. N=364, baseline 0.2230564439, candidate 0.2234823285. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=364, baseline 0.6373341919, candidate 0.6363219368. Score 0.0010122550260668. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 10. Equivalent UAD sphere point (0.24242424242424, 0.24242424242424, -0.93939393939394).

## Phase 23718

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20718](../../question_series/browse/water_enrichment.md#phase-20718) · [Earlier phase 20718](../../question_series/browse/water_enrichment.md#phase-20718) (four_fail) · Follow [23719](#phase-23719) / [23720](#phase-23720)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.014691701355581 | 67 | Cross-fitted calibration. N=556, baseline 0.2498692681, candidate 0.2351775667. |
| Evaluation Brier loss | pass | 0.011342748929822 | 95 | Evaluation. N=569, baseline 0.2460587869, candidate 0.234716038. |
| Evaluation squared angular loss | pass | 0.026826407737126 | 95 | Evaluation angular loss. N=569, baseline 0.6095732104, candidate 0.5827468027. |
| Weakest evaluation block, Brier loss | pass | 0.00049200083698722 | 95 | Four block gains 0.0004920008, 0.02203152, 0.006538773, 0.01117586. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2498692681, candidate 0.2351775667. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0004920008, 0.02203152, 0.006538773, 0.01117586. Score 0.00049200083698722. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23719 and 23720. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23719

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23718](#phase-23718) · [Earlier phase 20719](../../question_series/browse/water_compression.md#phase-20719) (incomplete) · Follow [23721](#phase-23721)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.29032838506523 | 95 | Clue absent 35/117, present 56/95; direction +1. |
| Evaluation rate difference | pass | 0.12820512820513 | 91 | Clue absent 38/114, present 42/91; direction +1. |
| Matched evaluation difference | pass | 0.12792902078616 | 205 | Matched 205/205 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.11721611721612 | 91 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 35/117, present 56/95; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.11721611721612. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23721. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23720

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23718](#phase-23718) · [Earlier phase 20720](../../question_series/browse/water_sphere.md#phase-20720) (mixed) · Follow [23722](#phase-23722)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.22686567164179 | 134 | Clue absent 84/210, present 84/134; direction +1. |
| Evaluation rate difference | pass | 0.28524390243902 | 164 | Clue absent 71/200, present 105/164; direction +1. |
| Matched evaluation difference | pass | 0.28614634590244 | 364 | Matched 364/364 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.27914634146341 | 164 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 84/210, present 84/134; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.27914634146341. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23722. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23721

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23719](#phase-23719) · [Earlier phase 20721](../../question_series/browse/water_erasure.md#phase-20721) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0047562040191801 | 35 | Ordinary brier. N=205, baseline 0.2354637803, candidate 0.2402199843. |
| Ordinary midpoint, log loss | fail | -0.010079910264647 | 35 | Ordinary log. N=205, baseline 0.6635805063, candidate 0.6736604166. |
| Sphere midpoint, Brier loss | fail | -0.0049199790406474 | 35 | Sphere brier. N=205, baseline 0.2354261977, candidate 0.2403461768. |
| Sphere midpoint, log loss | fail | -0.0104414840669 | 35 | Sphere log. N=205, baseline 0.6634986162, candidate 0.6739401003. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=205, baseline 0.2354637803, candidate 0.2402199843. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=205, baseline 0.6634986162, candidate 0.6739401003. Score -0.0104414840669. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23722

Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23720](#phase-23720) · [Earlier phase 20722](../../question_series/browse/water_overlap.md#phase-20722) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0014963652553787 | 59 | Ordinary brier. N=364, baseline 0.2370912355, candidate 0.2355948703. |
| Ordinary midpoint, log loss | pass | 0.0031470299603643 | 59 | Ordinary log. N=364, baseline 0.6672333095, candidate 0.6640862796. |
| Sphere midpoint, Brier loss | pass | 0.0016041095386407 | 59 | Sphere brier. N=364, baseline 0.2370282848, candidate 0.2354241753. |
| Sphere midpoint, log loss | pass | 0.0033750514295765 | 59 | Sphere log. N=364, baseline 0.6671057595, candidate 0.6637307081. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=364, baseline 0.2370912355, candidate 0.2355948703. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=364, baseline 0.6671057595, candidate 0.6637307081. Score 0.0033750514295765. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
