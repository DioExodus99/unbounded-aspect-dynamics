# Water exchange around an ion pair · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 23773

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [at least two current cone waters] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20773](../../question_series/browse/water_enrichment.md#phase-20773) · [Earlier phase 20773](../../question_series/browse/water_enrichment.md#phase-20773) (four_fail) · Follow [23774](#phase-23774) / [23775](#phase-23775)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00091968942761927 | 26 | Cross-fitted calibration. N=556, baseline 0.2417455509, candidate 0.2426652403. |
| Evaluation Brier loss | pass | 0.00070029160321486 | 38 | Evaluation. N=569, baseline 0.2373069046, candidate 0.236606613. |
| Evaluation squared angular loss | pass | 0.0011759161731105 | 38 | Evaluation angular loss. N=569, baseline 0.5905175077, candidate 0.5893415915. |
| Weakest evaluation block, Brier loss | fail | -0.00094636693803382 | 38 | Four block gains 0.002957872, 0.0009183016, -0.0009463669, 0.0001940383. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [at least two current cone waters] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2417455509, candidate 0.2426652403. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [six or more waters in the full shell]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.002957872, 0.0009183016, -0.0009463669, 0.0001940383. Score -0.00094636693803382. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23774 and 23775. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 23774

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [at least two current cone waters] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23773](#phase-23773) · [Earlier phase 20774](../../question_series/browse/water_compression.md#phase-20774) (four_fail) · Follow [23776](#phase-23776)

**Conclusion** · Supported — Evaluation rate difference. Failed — Calibration rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.051417004048583 | 38 | Clue absent 15/38, present 29/65; direction +1. |
| Evaluation rate difference | pass | 0.11428571428571 | 42 | Clue absent 18/42, present 38/70; direction +1. |
| Matched evaluation difference | fail | 0.092580982236155 | 70 | Matched 70/112 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.09047619047619 | 42 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [at least two current cone waters] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference. Failed — Calibration rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 15/38, present 29/65; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [six or more waters in the full shell], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.09047619047619. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23776. |

Ordinary decision code 9. Equivalent UAD sphere point (0.24615384615385, 0, -0.96923076923077).

## Phase 23775

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [at least two current cone waters] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23773](#phase-23773) · [Earlier phase 20775](../../question_series/browse/water_sphere.md#phase-20775) (mixed) · Follow [23777](#phase-23777)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.01778083028083 | 117 | Clue absent 70/117, present 207/336; direction +1. |
| Evaluation rate difference | fail | 0.059693699965193 | 119 | Clue absent 70/119, present 219/338; direction +1. |
| Matched evaluation difference | fail | 0.088245389775935 | 457 | Matched 457/457 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.051290338620655 | 119 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [at least two current cone waters] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 70/117, present 207/336; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [six or more waters in the full shell], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.051290338620655. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23777. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23776

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [at least two current cone waters] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23774](#phase-23774) · [Earlier phase 20776](../../question_series/browse/water_erasure.md#phase-20776) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00084880227103989 | 23 | Ordinary brier. N=112, baseline 0.2539808888, candidate 0.2548296911. |
| Ordinary midpoint, log loss | fail | -0.0017265768969725 | 23 | Ordinary log. N=112, baseline 0.7011751626, candidate 0.7029017395. |
| Sphere midpoint, Brier loss | fail | -0.00084706111862964 | 23 | Sphere brier. N=112, baseline 0.2539829145, candidate 0.2548299756. |
| Sphere midpoint, log loss | fail | -0.0017230251211562 | 23 | Sphere log. N=112, baseline 0.7011792939, candidate 0.702902319. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [at least two current cone waters] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=112, baseline 0.2539808888, candidate 0.2548296911. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [positive mean water projection toward the chloride]. Third clue [six or more waters in the full shell]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=112, baseline 0.7011792939, candidate 0.702902319. Score -0.0017230251211562. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23777

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [at least two current cone waters] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23775](#phase-23775) · [Earlier phase 20777](../../question_series/browse/water_overlap.md#phase-20777) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00030500682587301 | 117 | Ordinary brier. N=457, baseline 0.2327332062, candidate 0.2324281993. |
| Ordinary midpoint, log loss | pass | 0.00064292108093345 | 117 | Ordinary log. N=457, baseline 0.6582258479, candidate 0.6575829269. |
| Sphere midpoint, Brier loss | pass | 0.00030528119876169 | 117 | Sphere brier. N=457, baseline 0.2327332315, candidate 0.2324279503. |
| Sphere midpoint, log loss | pass | 0.00064350275928926 | 117 | Sphere log. N=457, baseline 0.6582258998, candidate 0.6575823971. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [at least two current cone waters] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=457, baseline 0.2327332062, candidate 0.2324281993. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [positive mean water projection toward the chloride]. Third clue [six or more waters in the full shell]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=457, baseline 0.6582258998, candidate 0.6575823971. Score 0.00064350275928926. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23778

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [at least two current cone waters] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20778](../../question_series/browse/water_enrichment.md#phase-20778) · [Earlier phase 20778](../../question_series/browse/water_enrichment.md#phase-20778) (four_pass) · Follow [23779](#phase-23779) / [23780](#phase-23780)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0042247173185549 | 15 | Cross-fitted calibration. N=556, baseline 0.2488167159, candidate 0.2445919986. |
| Evaluation Brier loss | fail | -0.0037351556255785 | 23 | Evaluation. N=569, baseline 0.247923816, candidate 0.2516589716. |
| Evaluation squared angular loss | fail | -0.002850122029341 | 23 | Evaluation angular loss. N=569, baseline 0.6124915984, candidate 0.6153417204. |
| Weakest evaluation block, Brier loss | fail | -0.0085622313462898 | 23 | Four block gains -0.008562231, -0.005170152, 0.007997715, -0.007172361. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [at least two current cone waters] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2488167159, candidate 0.2445919986. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [positive mean water projection toward the chloride]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.008562231, -0.005170152, 0.007997715, -0.007172361. Score -0.0085622313462898. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23779 and 23780. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23779

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [at least two current cone waters] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23778](#phase-23778) · [Earlier phase 20779](../../question_series/browse/water_compression.md#phase-20779) (four_fail) · Follow [23781](#phase-23781)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.052717391304348 | 23 | Clue absent 41/80, present 13/23; direction +1. |
| Evaluation rate difference | fail | -0.10714285714286 | 28 | Clue absent 42/84, present 11/28; direction +1. |
| Matched evaluation difference | fail | -0.12962240599157 | 109 | Matched 109/112 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.14285714285714 | 28 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [at least two current cone waters] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 41/80, present 13/23; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [positive mean water projection toward the chloride], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.14285714285714. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23781. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23780

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [at least two current cone waters] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23778](#phase-23778) · [Earlier phase 20780](../../question_series/browse/water_sphere.md#phase-20780) (mixed) · Follow [23782](#phase-23782)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16706960421135 | 223 | Clue absent 82/223, present 123/230; direction +1. |
| Evaluation rate difference | fail | 0.035671704934426 | 214 | Clue absent 91/214, present 112/243; direction +1. |
| Matched evaluation difference | fail | 0.029295962230015 | 457 | Matched 457/457 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.030998807738164 | 214 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [at least two current cone waters] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 82/223, present 123/230; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [positive mean water projection toward the chloride], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.030998807738164. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23782. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23781

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [at least two current cone waters] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23779](#phase-23779) · [Earlier phase 20781](../../question_series/browse/water_erasure.md#phase-20781) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00038436744554993 | 23 | Ordinary brier. N=112, baseline 0.2530342647, candidate 0.2526498972. |
| Ordinary midpoint, log loss | pass | 0.00077629589203221 | 23 | Ordinary log. N=112, baseline 0.6992311867, candidate 0.6984548908. |
| Sphere midpoint, Brier loss | pass | 0.00038653236216546 | 23 | Sphere brier. N=112, baseline 0.2530367267, candidate 0.2526501943. |
| Sphere midpoint, log loss | pass | 0.00078065999599763 | 23 | Sphere log. N=112, baseline 0.6992361475, candidate 0.6984554875. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [at least two current cone waters] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=112, baseline 0.2530342647, candidate 0.2526498972. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [six or more waters in the full shell]. Third clue [positive mean water projection toward the chloride]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=112, baseline 0.6992361475, candidate 0.6984554875. Score 0.00078065999599763. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23782

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [at least two current cone waters] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23780](#phase-23780) · [Earlier phase 20782](../../question_series/browse/water_overlap.md#phase-20782) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0023293908124812 | 58 | Ordinary brier. N=457, baseline 0.2472413845, candidate 0.2449119936. |
| Ordinary midpoint, log loss | pass | 0.0047323988651418 | 58 | Ordinary log. N=457, baseline 0.6876162638, candidate 0.6828838649. |
| Sphere midpoint, Brier loss | pass | 0.0023501206163951 | 58 | Sphere brier. N=457, baseline 0.2472452614, candidate 0.2448951408. |
| Sphere midpoint, log loss | pass | 0.0047762251507333 | 58 | Sphere log. N=457, baseline 0.687624325, candidate 0.6828480998. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [at least two current cone waters] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=457, baseline 0.2472413845, candidate 0.2449119936. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [positive mean water projection toward the chloride]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=457, baseline 0.687624325, candidate 0.6828480998. Score 0.0047762251507333. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23783

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20783](../../question_series/browse/water_enrichment.md#phase-20783) · [Earlier phase 20783](../../question_series/browse/water_enrichment.md#phase-20783) (mixed) · Follow [23784](#phase-23784) / [23785](#phase-23785)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0082213358082172 | 18 | Cross-fitted calibration. N=556, baseline 0.2462958521, candidate 0.2380745163. |
| Evaluation Brier loss | pass | 0.0055207653811372 | 30 | Evaluation. N=569, baseline 0.2402196517, candidate 0.2346988863. |
| Evaluation squared angular loss | pass | 0.012760086804401 | 30 | Evaluation angular loss. N=569, baseline 0.597915554, candidate 0.5851554672. |
| Weakest evaluation block, Brier loss | fail | -0.0034156414873661 | 30 | Four block gains 0.01187657, 0.01113436, 0.00515414, -0.003415641. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2462958521, candidate 0.2380745163. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.01187657, 0.01113436, 0.00515414, -0.003415641. Score -0.0034156414873661. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23784 and 23785. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23784

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23783](#phase-23783) · [Earlier phase 20784](../../question_series/browse/water_compression.md#phase-20784) (four_fail) · Follow [23786](#phase-23786)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.53859649122807 | 30 | Clue absent 15/38, present 28/30; direction +1. |
| Evaluation rate difference | pass | 0.47619047619048 | 21 | Clue absent 18/42, present 19/21; direction +1. |
| Matched evaluation difference | pass | 0.41543513957307 | 58 | Matched 58/63 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.42857142857143 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 15/38, present 28/30; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.42857142857143. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23786. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23785

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23783](#phase-23783) · [Earlier phase 20785](../../question_series/browse/water_sphere.md#phase-20785) (mixed) · Follow [23787](#phase-23787)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0065937516353551 | 197 | Clue absent 113/197, present 165/291; direction -1. |
| Evaluation rate difference | fail | -0.060517799352751 | 206 | Clue absent 118/206, present 190/300; direction -1. |
| Matched evaluation difference | fail | -0.031119593552072 | 506 | Matched 506/506 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.06537216828479 | 206 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 113/197, present 165/291; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.06537216828479. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23787. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23786

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23784](#phase-23784) · [Earlier phase 20786](../../question_series/browse/water_erasure.md#phase-20786) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 63 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 63 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 63 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 63 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 63 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [shell angular spread above the calibration median]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 63 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23787

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23785](#phase-23785) · [Earlier phase 20787](../../question_series/browse/water_overlap.md#phase-20787) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00017108674548563 | 197 | Ordinary brier. N=506, baseline 0.2398207764, candidate 0.2399918631. |
| Ordinary midpoint, log loss | fail | -0.00033266246515395 | 197 | Ordinary log. N=506, baseline 0.6726902072, candidate 0.6730228697. |
| Sphere midpoint, Brier loss | fail | -0.00016741432225634 | 197 | Sphere brier. N=506, baseline 0.2398207555, candidate 0.2399881699. |
| Sphere midpoint, log loss | fail | -0.00032518861179698 | 197 | Sphere log. N=506, baseline 0.6726901647, candidate 0.6730153533. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=506, baseline 0.2398207764, candidate 0.2399918631. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [shell angular spread above the calibration median]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=506, baseline 0.6726901647, candidate 0.6730153533. Score -0.00032518861179698. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23788

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20788](../../question_series/browse/water_enrichment.md#phase-20788) · [Earlier phase 20788](../../question_series/browse/water_enrichment.md#phase-20788) (four_pass) · Follow [23789](#phase-23789) / [23790](#phase-23790)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.009994625065044 | 18 | Cross-fitted calibration. N=556, baseline 0.2478508015, candidate 0.2378561764. |
| Evaluation Brier loss | pass | 0.0089079408106209 | 30 | Evaluation. N=569, baseline 0.2473120711, candidate 0.2384041303. |
| Evaluation squared angular loss | pass | 0.019814594037662 | 30 | Evaluation angular loss. N=569, baseline 0.6108217034, candidate 0.5910071094. |
| Weakest evaluation block, Brier loss | pass | 0.0038252120425909 | 30 | Four block gains 0.02402397, 0.004402041, 0.00890773, 0.003825212. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2478508015, candidate 0.2378561764. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02402397, 0.004402041, 0.00890773, 0.003825212. Score 0.0038252120425909. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23789 and 23790. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23789

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23788](#phase-23788) · [Earlier phase 20789](../../question_series/browse/water_compression.md#phase-20789) (four_fail) · Follow [23791](#phase-23791)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.2 | 30 | Clue absent 19/38, present 21/30; direction +1. |
| Evaluation rate difference | fail | 0 | 21 | Clue absent 22/42, present 11/21; direction +1. |
| Matched evaluation difference | fail | 0.0090311986863711 | 58 | Matched 58/63 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.047619047619048 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 19/38, present 21/30; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.047619047619048. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23791. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23790

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23788](#phase-23788) · [Earlier phase 20790](../../question_series/browse/water_sphere.md#phase-20790) (mixed) · Follow [23792](#phase-23792)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.20777295166327 | 197 | Clue absent 64/197, present 155/291; direction +1. |
| Evaluation rate difference | pass | 0.21113268608414 | 206 | Clue absent 65/206, present 158/300; direction +1. |
| Matched evaluation difference | pass | 0.21473063610823 | 506 | Matched 506/506 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.2062783171521 | 206 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 64/197, present 155/291; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.2062783171521. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23792. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23791

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23789](#phase-23789) · [Earlier phase 20791](../../question_series/browse/water_erasure.md#phase-20791) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0032489330727713 | 8 | Ordinary brier. N=63, baseline 0.2542106648, candidate 0.2574595978. |
| Ordinary midpoint, log loss | fail | -0.0069965797473394 | 8 | Ordinary log. N=63, baseline 0.7019931624, candidate 0.7089897422. |
| Sphere midpoint, Brier loss | fail | -0.0034396628437997 | 8 | Sphere brier. N=63, baseline 0.254283141, candidate 0.2577228038. |
| Sphere midpoint, log loss | fail | -0.0074744534729286 | 8 | Sphere log. N=63, baseline 0.7021498909, candidate 0.7096243444. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=63, baseline 0.2542106648, candidate 0.2574595978. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=63, baseline 0.7021498909, candidate 0.7096243444. Score -0.0074744534729286. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23792

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23790](#phase-23790) · [Earlier phase 20792](../../question_series/browse/water_overlap.md#phase-20792) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00061971734462224 | 40 | Ordinary brier. N=506, baseline 0.2385897147, candidate 0.2392094321. |
| Ordinary midpoint, log loss | fail | -0.0012129255765205 | 40 | Ordinary log. N=506, baseline 0.6700072912, candidate 0.6712202168. |
| Sphere midpoint, Brier loss | fail | -0.00060712657837034 | 40 | Sphere brier. N=506, baseline 0.2385381768, candidate 0.2391453033. |
| Sphere midpoint, log loss | fail | -0.0011856305534124 | 40 | Sphere log. N=506, baseline 0.6698985032, candidate 0.6710841337. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [six or more waters in the full shell] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=506, baseline 0.2385897147, candidate 0.2392094321. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=506, baseline 0.6698985032, candidate 0.6710841337. Score -0.0011856305534124. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23793

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20793](../../question_series/browse/water_enrichment.md#phase-20793) · [Earlier phase 20793](../../question_series/browse/water_enrichment.md#phase-20793) (mixed) · Follow [23794](#phase-23794) / [23795](#phase-23795)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0044986286423202 | 27 | Cross-fitted calibration. N=556, baseline 0.2459075433, candidate 0.2414089147. |
| Evaluation Brier loss | pass | 0.011063349961625 | 39 | Evaluation. N=569, baseline 0.2407897523, candidate 0.2297264023. |
| Evaluation squared angular loss | pass | 0.022369165624538 | 39 | Evaluation angular loss. N=569, baseline 0.5987932797, candidate 0.576424114. |
| Weakest evaluation block, Brier loss | pass | 0.0032769665325587 | 39 | Four block gains 0.007277131, 0.01508926, 0.02065811, 0.003276967. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2459075433, candidate 0.2414089147. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.007277131, 0.01508926, 0.02065811, 0.003276967. Score 0.0032769665325587. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23794 and 23795. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23794

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23793](#phase-23793) · [Earlier phase 20794](../../question_series/browse/water_compression.md#phase-20794) (four_fail) · Follow [23796](#phase-23796)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.34423076923077 | 39 | Clue absent 34/80, present 30/39; direction +1. |
| Evaluation rate difference | pass | 0.44137466307278 | 53 | Clue absent 39/84, present 48/53; direction +1. |
| Matched evaluation difference | pass | 0.41754372536262 | 136 | Matched 136/137 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.42250673854447 | 53 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 34/80, present 30/39; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.42250673854447. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23796. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23795

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23793](#phase-23793) · [Earlier phase 20795](../../question_series/browse/water_sphere.md#phase-20795) (mixed) · Follow [23797](#phase-23797)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.028437428506063 | 155 | Clue absent 94/155, present 163/282; direction -1. |
| Evaluation rate difference | fail | -0.0092828540225701 | 164 | Clue absent 97/164, present 161/268; direction -1. |
| Matched evaluation difference | fail | -0.0079555952571826 | 432 | Matched 432/432 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.01538041499818 | 164 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 94/155, present 163/282; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.01538041499818. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23797. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23796

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23794](#phase-23794) · [Earlier phase 20796](../../question_series/browse/water_erasure.md#phase-20796) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0058278730062115 | 8 | Ordinary brier. N=137, baseline 0.2110282387, candidate 0.2168561117. |
| Ordinary midpoint, log loss | fail | -0.012513518891525 | 8 | Ordinary log. N=137, baseline 0.6130491302, candidate 0.6255626491. |
| Sphere midpoint, Brier loss | fail | -0.0063242966144028 | 8 | Sphere brier. N=137, baseline 0.2101664547, candidate 0.2164907513. |
| Sphere midpoint, log loss | fail | -0.013648712391858 | 8 | Sphere log. N=137, baseline 0.6111500625, candidate 0.6247987748. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=137, baseline 0.2110282387, candidate 0.2168561117. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=137, baseline 0.6111500625, candidate 0.6247987748. Score -0.013648712391858. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23797

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23795](#phase-23795) · [Earlier phase 20797](../../question_series/browse/water_overlap.md#phase-20797) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00029717470671939 | 119 | Ordinary brier. N=432, baseline 0.2407378748, candidate 0.2404407001. |
| Ordinary midpoint, log loss | pass | 0.00061406043546786 | 119 | Ordinary log. N=432, baseline 0.6745142376, candidate 0.6739001772. |
| Sphere midpoint, Brier loss | pass | 0.00029760740095869 | 119 | Sphere brier. N=432, baseline 0.2407378426, candidate 0.2404402352. |
| Sphere midpoint, log loss | pass | 0.00061494966496434 | 119 | Sphere log. N=432, baseline 0.6745141729, candidate 0.6738992233. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=432, baseline 0.2407378748, candidate 0.2404407001. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [six or more waters in the full shell]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=432, baseline 0.6745141729, candidate 0.6738992233. Score 0.00061494966496434. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23798

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20798](../../question_series/browse/water_enrichment.md#phase-20798) · [Earlier phase 20798](../../question_series/browse/water_enrichment.md#phase-20798) (four_pass) · Follow [23799](#phase-23799) / [23800](#phase-23800)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.01309550945373 | 27 | Cross-fitted calibration. N=556, baseline 0.2473368288, candidate 0.2342413193. |
| Evaluation Brier loss | pass | 0.010639554391721 | 39 | Evaluation. N=569, baseline 0.2456700321, candidate 0.2350304777. |
| Evaluation squared angular loss | pass | 0.025313332614006 | 39 | Evaluation angular loss. N=569, baseline 0.6081644041, candidate 0.5828510715. |
| Weakest evaluation block, Brier loss | pass | 0.0023731269497488 | 39 | Four block gains 0.02774825, 0.008464204, 0.0102927, 0.002373127. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2473368288, candidate 0.2342413193. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02774825, 0.008464204, 0.0102927, 0.002373127. Score 0.0023731269497488. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23799 and 23800. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23799

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23798](#phase-23798) · [Earlier phase 20799](../../question_series/browse/water_compression.md#phase-20799) (four_fail) · Follow [23801](#phase-23801)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12852564102564 | 39 | Clue absent 41/80, present 25/39; direction +1. |
| Evaluation rate difference | fail | 0.084905660377358 | 53 | Clue absent 42/84, present 31/53; direction +1. |
| Matched evaluation difference | fail | 0.09709518159899 | 136 | Matched 136/137 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.066037735849057 | 53 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 41/80, present 25/39; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.066037735849057. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23801. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23800

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23798](#phase-23798) · [Earlier phase 20800](../../question_series/browse/water_sphere.md#phase-20800) (mixed) · Follow [23802](#phase-23802)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.26449325097232 | 155 | Clue absent 42/155, present 151/282; direction +1. |
| Evaluation rate difference | pass | 0.24053512923189 | 164 | Clue absent 45/164, present 138/268; direction +1. |
| Matched evaluation difference | pass | 0.21288088748406 | 432 | Matched 432/432 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.23443756825628 | 164 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 42/155, present 151/282; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.23443756825628. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23802. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23801

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23799](#phase-23799) · [Earlier phase 20801](../../question_series/browse/water_erasure.md#phase-20801) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0025177729322092 | 8 | Ordinary brier. N=137, baseline 0.2479354395, candidate 0.2504532124. |
| Ordinary midpoint, log loss | fail | -0.0052376765008955 | 8 | Ordinary log. N=137, baseline 0.6889972023, candidate 0.6942348788. |
| Sphere midpoint, Brier loss | fail | -0.0026271843776628 | 8 | Sphere brier. N=137, baseline 0.247939617, candidate 0.2505668014. |
| Sphere midpoint, log loss | fail | -0.00549860027898 | 8 | Sphere log. N=137, baseline 0.6890057964, candidate 0.6945043967. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=137, baseline 0.2479354395, candidate 0.2504532124. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=137, baseline 0.6890057964, candidate 0.6945043967. Score -0.00549860027898. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23802

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23800](#phase-23800) · [Earlier phase 20802](../../question_series/browse/water_overlap.md#phase-20802) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 7.9515769142308e-05 | 58 | Ordinary brier. N=432, baseline 0.233567576, candidate 0.2334880602. |
| Ordinary midpoint, log loss | pass | 0.00012725569172456 | 58 | Ordinary log. N=432, baseline 0.65955015, candidate 0.6594228943. |
| Sphere midpoint, Brier loss | pass | 6.8288394737021e-05 | 58 | Sphere brier. N=432, baseline 0.2334273028, candidate 0.2333590144. |
| Sphere midpoint, log loss | pass | 0.00010170336469451 | 58 | Sphere log. N=432, baseline 0.6592439191, candidate 0.6591422158. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=432, baseline 0.233567576, candidate 0.2334880602. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=432, baseline 0.6592439191, candidate 0.6591422158. Score 0.00010170336469451. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23803

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20803](../../question_series/browse/water_enrichment.md#phase-20803) · [Earlier phase 20803](../../question_series/browse/water_enrichment.md#phase-20803) (four_pass) · Follow [23804](#phase-23804) / [23805](#phase-23805)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0081757379343329 | 35 | Cross-fitted calibration. N=556, baseline 0.2424207264, candidate 0.2342449885. |
| Evaluation Brier loss | pass | 0.004544520950873 | 48 | Evaluation. N=569, baseline 0.2320587504, candidate 0.2275142295. |
| Evaluation squared angular loss | pass | 0.015013598271985 | 48 | Evaluation angular loss. N=569, baseline 0.581851616, candidate 0.5668380177. |
| Weakest evaluation block, Brier loss | fail | -0.0029154104683921 | 48 | Four block gains -0.0004586881, 0.008818103, 0.01442779, -0.00291541. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2424207264, candidate 0.2342449885. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0004586881, 0.008818103, 0.01442779, -0.00291541. Score -0.0029154104683921. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23804 and 23805. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23804

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23803](#phase-23803) · [Earlier phase 20804](../../question_series/browse/water_compression.md#phase-20804) (four_fail) · Follow [23806](#phase-23806)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.4031862745098 | 48 | Clue absent 23/48, present 60/68; direction +1. |
| Evaluation rate difference | pass | 0.32330827067669 | 42 | Clue absent 24/42, present 68/76; direction +1. |
| Matched evaluation difference | pass | 0.3000768935025 | 113 | Matched 113/118 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.29949874686717 | 42 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 23/48, present 60/68; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.29949874686717. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23806. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23805

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23803](#phase-23803) · [Earlier phase 20805](../../question_series/browse/water_sphere.md#phase-20805) (four_pass) · Follow [23807](#phase-23807)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.035805626598465 | 187 | Clue absent 105/187, present 133/253; direction -1. |
| Evaluation rate difference | fail | -0.031820883693283 | 206 | Clue absent 112/206, present 141/245; direction -1. |
| Matched evaluation difference | fail | 0.010222574272918 | 451 | Matched 451/451 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.036675252625322 | 206 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 105/187, present 133/253; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.036675252625322. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23807. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23806

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23804](#phase-23804) · [Earlier phase 20806](../../question_series/browse/water_erasure.md#phase-20806) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 118 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 118 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 118 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 118 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 118 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 118 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23807

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23805](#phase-23805) · [Earlier phase 20807](../../question_series/browse/water_overlap.md#phase-20807) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00050278048666158 | 187 | Ordinary brier. N=451, baseline 0.247027413, candidate 0.2475301934. |
| Ordinary midpoint, log loss | fail | -0.0010119782249768 | 187 | Ordinary log. N=451, baseline 0.6871948647, candidate 0.6882068429. |
| Sphere midpoint, Brier loss | fail | -0.00050270853625148 | 187 | Sphere brier. N=451, baseline 0.2470273065, candidate 0.2475300151. |
| Sphere midpoint, log loss | fail | -0.0010118342544168 | 187 | Sphere log. N=451, baseline 0.6871946518, candidate 0.6882064861. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=451, baseline 0.247027413, candidate 0.2475301934. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=451, baseline 0.6871946518, candidate 0.6882064861. Score -0.0010118342544168. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23808

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20808](../../question_series/browse/water_enrichment.md#phase-20808) · [Earlier phase 20808](../../question_series/browse/water_enrichment.md#phase-20808) (four_pass) · Follow [23809](#phase-23809) / [23810](#phase-23810)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0054972224586314 | 35 | Cross-fitted calibration. N=556, baseline 0.2444676146, candidate 0.2389703921. |
| Evaluation Brier loss | pass | 0.0055381150328358 | 48 | Evaluation. N=569, baseline 0.2411576568, candidate 0.2356195418. |
| Evaluation squared angular loss | pass | 0.014935287842151 | 48 | Evaluation angular loss. N=569, baseline 0.599431177, candidate 0.5844958891. |
| Weakest evaluation block, Brier loss | fail | -0.0020571988586129 | 48 | Four block gains 0.02107628, -0.002057199, 0.008645921, 0.001038389. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2444676146, candidate 0.2389703921. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.02107628, -0.002057199, 0.008645921, 0.001038389. Score -0.0020571988586129. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23809 and 23810. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23809

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23808](#phase-23808) · [Earlier phase 20809](../../question_series/browse/water_compression.md#phase-20809) (four_fail) · Follow [23811](#phase-23811)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.14093137254902 | 48 | Clue absent 25/48, present 45/68; direction +1. |
| Evaluation rate difference | pass | 0.28195488721805 | 42 | Clue absent 18/42, present 54/76; direction +1. |
| Matched evaluation difference | pass | 0.26528258362168 | 113 | Matched 113/118 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.25814536340852 | 42 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 25/48, present 45/68; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.25814536340852. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23811. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23810

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23808](#phase-23808) · [Earlier phase 20810](../../question_series/browse/water_sphere.md#phase-20810) (four_pass) · Follow [23812](#phase-23812)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.20762613345734 | 187 | Clue absent 58/187, present 131/253; direction +1. |
| Evaluation rate difference | pass | 0.13443629879136 | 206 | Clue absent 69/206, present 115/245; direction +1. |
| Matched evaluation difference | pass | 0.12891411918872 | 451 | Matched 451/451 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.12958192985932 | 206 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 58/187, present 131/253; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.12958192985932. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23812. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23811

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23809](#phase-23809) · [Earlier phase 20811](../../question_series/browse/water_erasure.md#phase-20811) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 118 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 118 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 118 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 118 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 118 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 118 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23812

Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23810](#phase-23810) · [Earlier phase 20812](../../question_series/browse/water_overlap.md#phase-20812) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0013560627116106 | 41 | Ordinary brier. N=451, baseline 0.2376335856, candidate 0.2389896483. |
| Ordinary midpoint, log loss | fail | -0.0028030151065519 | 41 | Ordinary log. N=451, baseline 0.668041415, candidate 0.6708444301. |
| Sphere midpoint, Brier loss | fail | -0.0013775815736949 | 41 | Sphere brier. N=451, baseline 0.2376015266, candidate 0.2389791082. |
| Sphere midpoint, log loss | fail | -0.002849618430304 | 41 | Sphere log. N=451, baseline 0.6679727107, candidate 0.6708223291. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=451, baseline 0.2376335856, candidate 0.2389896483. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=451, baseline 0.6679727107, candidate 0.6708223291. Score -0.002849618430304. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23813

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [six or more waters in the full shell] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20813](../../question_series/browse/water_enrichment.md#phase-20813) · [Earlier phase 20813](../../question_series/browse/water_enrichment.md#phase-20813) (four_pass) · Follow [23814](#phase-23814) / [23815](#phase-23815)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.010633268394701 | 18 | Cross-fitted calibration. N=556, baseline 0.2461079621, candidate 0.2354746937. |
| Evaluation Brier loss | pass | 0.011787490651339 | 30 | Evaluation. N=569, baseline 0.2399033923, candidate 0.2281159016. |
| Evaluation squared angular loss | pass | 0.024621122779322 | 30 | Evaluation angular loss. N=569, baseline 0.5973023682, candidate 0.5726812454. |
| Weakest evaluation block, Brier loss | fail | -4.9527214149303e-06 | 30 | Four block gains 0.0285209, -4.952721e-06, 0.01686022, 0.009189156. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [six or more waters in the full shell] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2461079621, candidate 0.2354746937. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0285209, -4.952721e-06, 0.01686022, 0.009189156. Score -4.9527214149303e-06. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23814 and 23815. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23814

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [six or more waters in the full shell] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23813](#phase-23813) · [Earlier phase 20814](../../question_series/browse/water_compression.md#phase-20814) (four_fail) · Follow [23816](#phase-23816)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.51666666666667 | 30 | Clue absent 15/36, present 28/30; direction +1. |
| Evaluation rate difference | pass | 0.43107769423559 | 21 | Clue absent 18/38, present 19/21; direction +1. |
| Matched evaluation difference | pass | 0.39393939393939 | 53 | Matched 53/59 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.38345864661654 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [six or more waters in the full shell] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 15/36, present 28/30; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.38345864661654. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23816. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23815

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [six or more waters in the full shell] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23813](#phase-23813) · [Earlier phase 20815](../../question_series/browse/water_sphere.md#phase-20815) (four_pass) · Follow [23817](#phase-23817)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11929061113126 | 199 | Clue absent 151/291, present 127/199; direction +1. |
| Evaluation rate difference | pass | 0.19490895577852 | 234 | Clue absent 142/276, present 166/234; direction +1. |
| Matched evaluation difference | pass | 0.19671534056619 | 510 | Matched 510/510 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.19063545150502 | 234 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [six or more waters in the full shell] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 151/291, present 127/199; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.19063545150502. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23817. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23816

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [six or more waters in the full shell] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23814](#phase-23814) · [Earlier phase 20816](../../question_series/browse/water_erasure.md#phase-20816) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 59 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 59 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 59 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 59 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [six or more waters in the full shell] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 59 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [shell angular spread above the calibration median]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 59 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23817

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [six or more waters in the full shell] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23815](#phase-23815) · [Earlier phase 20817](../../question_series/browse/water_overlap.md#phase-20817) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0018113435178867 | 88 | Ordinary brier. N=510, baseline 0.2354655072, candidate 0.2336541637. |
| Ordinary midpoint, log loss | pass | 0.0045005692873508 | 88 | Ordinary log. N=510, baseline 0.6637258287, candidate 0.6592252594. |
| Sphere midpoint, Brier loss | pass | 0.0021029832636718 | 88 | Sphere brier. N=510, baseline 0.2354410785, candidate 0.2333380953. |
| Sphere midpoint, log loss | pass | 0.0051847685073914 | 88 | Sphere log. N=510, baseline 0.6636747143, candidate 0.6584899458. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [six or more waters in the full shell] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=510, baseline 0.2354655072, candidate 0.2336541637. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=510, baseline 0.6636747143, candidate 0.6584899458. Score 0.0051847685073914. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23818

Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [six or more waters in the full shell] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20818](../../question_series/browse/water_enrichment.md#phase-20818) · [Earlier phase 20818](../../question_series/browse/water_enrichment.md#phase-20818) (mixed) · Follow [23819](#phase-23819) / [23820](#phase-23820)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.014494958416769 | 18 | Cross-fitted calibration. N=556, baseline 0.249571833, candidate 0.2350768745. |
| Evaluation Brier loss | pass | 0.013366284768113 | 30 | Evaluation. N=569, baseline 0.2493290285, candidate 0.2359627437. |
| Evaluation squared angular loss | pass | 0.028821642597983 | 30 | Evaluation angular loss. N=569, baseline 0.6144647247, candidate 0.5856430821. |
| Weakest evaluation block, Brier loss | pass | 0.0032080205632793 | 30 | Four block gains 0.003208021, 0.02430776, 0.005340166, 0.01466584. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [six or more waters in the full shell] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.249571833, candidate 0.2350768745. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.003208021, 0.02430776, 0.005340166, 0.01466584. Score 0.0032080205632793. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23819 and 23820. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23819

Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [six or more waters in the full shell] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23818](#phase-23818) · [Earlier phase 20819](../../question_series/browse/water_compression.md#phase-20819) (four_fail) · Follow [23821](#phase-23821)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25555555555556 | 30 | Clue absent 16/36, present 21/30; direction +1. |
| Evaluation rate difference | pass | 0.15538847117794 | 21 | Clue absent 14/38, present 11/21; direction +1. |
| Matched evaluation difference | pass | 0.24242424242424 | 53 | Matched 53/59 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.1077694235589 | 21 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [six or more waters in the full shell] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 16/36, present 21/30; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.1077694235589. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23821. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23820

Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [six or more waters in the full shell] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23818](#phase-23818) · [Earlier phase 20820](../../question_series/browse/water_sphere.md#phase-20820) (four_fail) · Follow [23822](#phase-23822)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.24403805971438 | 199 | Clue absent 103/291, present 119/199; direction +1. |
| Evaluation rate difference | pass | 0.23699368264586 | 234 | Clue absent 95/276, present 136/234; direction +1. |
| Matched evaluation difference | pass | 0.23788248847715 | 510 | Matched 510/510 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.23272017837235 | 234 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [six or more waters in the full shell] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 103/291, present 119/199; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.23272017837235. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23822. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23821

Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [six or more waters in the full shell] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23819](#phase-23819) · [Earlier phase 20821](../../question_series/browse/water_erasure.md#phase-20821) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 0 | Ordinary brier. Scored 59 cases, minimum required support 0. |
| Ordinary midpoint, log loss | insufficient | — | 0 | Ordinary log. Scored 59 cases, minimum required support 0. |
| Sphere midpoint, Brier loss | insufficient | — | 0 | Sphere brier. Scored 59 cases, minimum required support 0. |
| Sphere midpoint, log loss | insufficient | — | 0 | Sphere log. Scored 59 cases, minimum required support 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [six or more waters in the full shell] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 59 cases, minimum required support 0. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [shell angular spread above the calibration median]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 59 cases, minimum required support 0. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23822

Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [six or more waters in the full shell] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23820](#phase-23820) · [Earlier phase 20822](../../question_series/browse/water_overlap.md#phase-20822) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00041027571801591 | 88 | Ordinary brier. N=510, baseline 0.2371937441, candidate 0.2367834684. |
| Ordinary midpoint, log loss | pass | 0.00083744539016162 | 88 | Ordinary log. N=510, baseline 0.667312848, candidate 0.6664754026. |
| Sphere midpoint, Brier loss | pass | 0.00044652336474013 | 88 | Sphere brier. N=510, baseline 0.2371484844, candidate 0.2367019611. |
| Sphere midpoint, log loss | pass | 0.00091270069694471 | 88 | Sphere log. N=510, baseline 0.6672198218, candidate 0.6663071211. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [six or more waters in the full shell] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=510, baseline 0.2371937441, candidate 0.2367834684. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=510, baseline 0.6672198218, candidate 0.6663071211. Score 0.00091270069694471. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
