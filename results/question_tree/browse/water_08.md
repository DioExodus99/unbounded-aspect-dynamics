# Water exchange around an ion pair · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 23823

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20823](../../question_series/browse/water_enrichment.md#phase-20823) · [Earlier phase 20823](../../question_series/browse/water_enrichment.md#phase-20823) (four_fail) · Follow [23824](#phase-23824) / [23825](#phase-23825)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0067607293073814 | 27 | Cross-fitted calibration. N=556, baseline 0.2462079714, candidate 0.2394472421. |
| Evaluation Brier loss | pass | 0.016782518749397 | 39 | Evaluation. N=569, baseline 0.2395438752, candidate 0.2227613564. |
| Evaluation squared angular loss | pass | 0.033042831773113 | 39 | Evaluation angular loss. N=569, baseline 0.5968513298, candidate 0.563808498. |
| Weakest evaluation block, Brier loss | pass | 0.0082347726443279 | 39 | Four block gains 0.02926289, 0.008234773, 0.02215399, 0.01356277. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2462079714, candidate 0.2394472421. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02926289, 0.008234773, 0.02215399, 0.01356277. Score 0.0082347726443279. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23824 and 23825. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23824

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23823](#phase-23823) · [Earlier phase 20824](../../question_series/browse/water_compression.md#phase-20824) (four_fail) · Follow [23826](#phase-23826)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.32619279454722 | 39 | Clue absent 35/79, present 30/39; direction +1. |
| Evaluation rate difference | pass | 0.56719883889695 | 53 | Clue absent 22/65, present 48/53; direction +1. |
| Matched evaluation difference | pass | 0.56579203109815 | 116 | Matched 116/118 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.54833091436865 | 53 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 35/79, present 30/39; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.54833091436865. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23826. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23825

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23823](#phase-23823) · [Earlier phase 20825](../../question_series/browse/water_sphere.md#phase-20825) (mixed) · Follow [23827](#phase-23827)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12966893039049 | 190 | Clue absent 131/248, present 125/190; direction +1. |
| Evaluation rate difference | pass | 0.1240009543123 | 202 | Clue absent 138/249, present 137/202; direction +1. |
| Matched evaluation difference | pass | 0.12271598089931 | 451 | Matched 451/451 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.11905045926279 | 202 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 131/248, present 125/190; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.11905045926279. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23827. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23826

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23824](#phase-23824) · [Earlier phase 20826](../../question_series/browse/water_erasure.md#phase-20826) (mixed)

**Conclusion** · Supported — Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -8.838999242336e-05 | 17 | Ordinary brier. N=118, baseline 0.2034659543, candidate 0.2035543443. |
| Ordinary midpoint, log loss | pass | 2.8302517553258e-05 | 17 | Ordinary log. N=118, baseline 0.5972744573, candidate 0.5972461548. |
| Sphere midpoint, Brier loss | pass | 7.1206971850785e-05 | 17 | Sphere brier. N=118, baseline 0.2025578201, candidate 0.2024866132. |
| Sphere midpoint, log loss | pass | 0.0004252796674783 | 17 | Sphere log. N=118, baseline 0.5952559391, candidate 0.5948306594. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Failed — Ordinary midpoint, Brier loss. Ordinary midpoint, Brier loss. Ordinary brier. N=118, baseline 0.2034659543, candidate 0.2035543443. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [shell angular spread above the calibration median]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=118, baseline 0.5952559391, candidate 0.5948306594. Score 0.0004252796674783. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 23827

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23825](#phase-23825) · [Earlier phase 20827](../../question_series/browse/water_overlap.md#phase-20827) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0011691853691689 | 60 | Ordinary brier. N=451, baseline 0.2356364945, candidate 0.2344673091. |
| Ordinary midpoint, log loss | pass | 0.0025006298076746 | 60 | Ordinary log. N=451, baseline 0.6640337758, candidate 0.661533146. |
| Sphere midpoint, Brier loss | pass | 0.0011971551818352 | 60 | Sphere brier. N=451, baseline 0.2356191716, candidate 0.2344220164. |
| Sphere midpoint, log loss | pass | 0.0025617439102071 | 60 | Sphere log. N=451, baseline 0.6639969608, candidate 0.6614352169. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=451, baseline 0.2356364945, candidate 0.2344673091. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=451, baseline 0.6639969608, candidate 0.6614352169. Score 0.0025617439102071. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23828

Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20828](../../question_series/browse/water_enrichment.md#phase-20828) · [Earlier phase 20828](../../question_series/browse/water_enrichment.md#phase-20828) (four_pass) · Follow [23829](#phase-23829) / [23830](#phase-23830)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.015330401973013 | 27 | Cross-fitted calibration. N=556, baseline 0.2495029452, candidate 0.2341725432. |
| Evaluation Brier loss | pass | 0.013892023229161 | 39 | Evaluation. N=569, baseline 0.2462363251, candidate 0.2323443019. |
| Evaluation squared angular loss | pass | 0.030992047028664 | 39 | Evaluation angular loss. N=569, baseline 0.6100842328, candidate 0.5790921858. |
| Weakest evaluation block, Brier loss | pass | 0.005559668700761 | 39 | Four block gains 0.005559669, 0.02588776, 0.006267975, 0.01281263. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2495029452, candidate 0.2341725432. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.005559669, 0.02588776, 0.006267975, 0.01281263. Score 0.005559668700761. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23829 and 23830. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23829

Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23828](#phase-23828) · [Earlier phase 20829](../../question_series/browse/water_compression.md#phase-20829) (four_fail) · Follow [23831](#phase-23831)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.2106458941902 | 39 | Clue absent 34/79, present 25/39; direction +1. |
| Evaluation rate difference | fail | 0.061828737300435 | 53 | Clue absent 34/65, present 31/53; direction +1. |
| Matched evaluation difference | fail | 0.090767735665695 | 116 | Matched 116/118 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.042960812772134 | 53 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 34/79, present 25/39; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.042960812772134. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23831. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23830

Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23828](#phase-23828) · [Earlier phase 20830](../../question_series/browse/water_sphere.md#phase-20830) (four_fail) · Follow [23832](#phase-23832)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.26252122241087 | 190 | Clue absent 85/248, present 115/190; direction +1. |
| Evaluation rate difference | pass | 0.27305260646547 | 202 | Clue absent 75/249, present 116/202; direction +1. |
| Matched evaluation difference | pass | 0.2645946680064 | 451 | Matched 451/451 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.26810211141596 | 202 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 85/248, present 115/190; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.26810211141596. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23832. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23831

Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23829](#phase-23829) · [Earlier phase 20831](../../question_series/browse/water_erasure.md#phase-20831) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0030581074408437 | 8 | Ordinary brier. N=118, baseline 0.2484041479, candidate 0.2514622553. |
| Ordinary midpoint, log loss | fail | -0.0062783619442617 | 8 | Ordinary log. N=118, baseline 0.6899351227, candidate 0.6962134846. |
| Sphere midpoint, Brier loss | fail | -0.0032255847398157 | 8 | Sphere brier. N=118, baseline 0.248399781, candidate 0.2516253658. |
| Sphere midpoint, log loss | fail | -0.006651888722911 | 8 | Sphere log. N=118, baseline 0.6899260664, candidate 0.6965779551. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=118, baseline 0.2484041479, candidate 0.2514622553. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=118, baseline 0.6899260664, candidate 0.6965779551. Score -0.006651888722911. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23832

Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23830](#phase-23830) · [Earlier phase 20832](../../question_series/browse/water_overlap.md#phase-20832) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0012207556478026 | 94 | Ordinary brier. N=451, baseline 0.2319543209, candidate 0.2307335652. |
| Ordinary midpoint, log loss | pass | 0.0025737271579764 | 94 | Ordinary log. N=451, baseline 0.6566797783, candidate 0.6541060511. |
| Sphere midpoint, Brier loss | pass | 0.0012695910573021 | 94 | Sphere brier. N=451, baseline 0.2318674573, candidate 0.2305978662. |
| Sphere midpoint, log loss | pass | 0.002679290957336 | 94 | Sphere log. N=451, baseline 0.6564997845, candidate 0.6538204936. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=451, baseline 0.2319543209, candidate 0.2307335652. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [shell angular spread above the calibration median]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=451, baseline 0.6564997845, candidate 0.6538204936. Score 0.002679290957336. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23833

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20833](../../question_series/browse/water_enrichment.md#phase-20833) · [Earlier phase 20833](../../question_series/browse/water_enrichment.md#phase-20833) (mixed) · Follow [23834](#phase-23834) / [23835](#phase-23835)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.013168102141921 | 48 | Cross-fitted calibration. N=556, baseline 0.2463065246, candidate 0.2331384225. |
| Evaluation Brier loss | pass | 0.017545740447266 | 68 | Evaluation. N=569, baseline 0.2391262627, candidate 0.2215805222. |
| Evaluation squared angular loss | pass | 0.039975400850464 | 68 | Evaluation angular loss. N=569, baseline 0.5961639518, candidate 0.5561885509. |
| Weakest evaluation block, Brier loss | pass | 0.0078543657850633 | 68 | Four block gains 0.02630321, 0.0210223, 0.01911584, 0.007854366. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2463065246, candidate 0.2331384225. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02630321, 0.0210223, 0.01911584, 0.007854366. Score 0.0078543657850633. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23834 and 23835. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23834

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23833](#phase-23833) · [Earlier phase 20834](../../question_series/browse/water_compression.md#phase-20834) (mixed) · Follow [23836](#phase-23836)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.44716775599129 | 68 | Clue absent 47/108, present 60/68; direction +1. |
| Evaluation rate difference | pass | 0.46616541353383 | 76 | Clue absent 39/91, present 68/76; direction +1. |
| Matched evaluation difference | pass | 0.46516929016929 | 161 | Matched 161/167 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.45300751879699 | 76 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 47/108, present 60/68; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.45300751879699. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23836. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23835

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23833](#phase-23833) · [Earlier phase 20835](../../question_series/browse/water_sphere.md#phase-20835) (mixed) · Follow [23837](#phase-23837)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.046683116367452 | 161 | Clue absent 119/219, present 95/161; direction +1. |
| Evaluation rate difference | pass | 0.11103038805521 | 179 | Clue absent 121/223, present 117/179; direction +1. |
| Matched evaluation difference | pass | 0.11135248824812 | 402 | Matched 402/402 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.10544379587644 | 179 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 119/219, present 95/161; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.10544379587644. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23837. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 23836

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23834](#phase-23834) · [Earlier phase 20836](../../question_series/browse/water_erasure.md#phase-20836) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0036050794625194 | 22 | Ordinary brier. N=167, baseline 0.1916267574, candidate 0.1952318369. |
| Ordinary midpoint, log loss | fail | -0.0066989968405147 | 22 | Ordinary log. N=167, baseline 0.5679478764, candidate 0.5746468732. |
| Sphere midpoint, Brier loss | fail | -0.0031678746694439 | 22 | Sphere brier. N=167, baseline 0.1899523106, candidate 0.1931201852. |
| Sphere midpoint, log loss | fail | -0.00479612830368 | 22 | Sphere log. N=167, baseline 0.5634793456, candidate 0.5682754739. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=167, baseline 0.1916267574, candidate 0.1952318369. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=167, baseline 0.5634793456, candidate 0.5682754739. Score -0.00479612830368. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23837

Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23835](#phase-23835) · [Earlier phase 20837](../../question_series/browse/water_overlap.md#phase-20837) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -2.3296275092261e-05 | 143 | Ordinary brier. N=402, baseline 0.2412109523, candidate 0.2412342485. |
| Ordinary midpoint, log loss | fail | -4.8118053269763e-05 | 143 | Ordinary log. N=402, baseline 0.675464979, candidate 0.675513097. |
| Sphere midpoint, Brier loss | fail | -2.3532723583297e-05 | 143 | Sphere brier. N=402, baseline 0.2412091833, candidate 0.241232716. |
| Sphere midpoint, log loss | fail | -4.860542618268e-05 | 143 | Sphere log. N=402, baseline 0.6754613537, candidate 0.6755099591. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=402, baseline 0.2412109523, candidate 0.2412342485. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=402, baseline 0.6754613537, candidate 0.6755099591. Score -4.860542618268e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23838

Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20838](../../question_series/browse/water_enrichment.md#phase-20838) · [Earlier phase 20838](../../question_series/browse/water_enrichment.md#phase-20838) (four_pass) · Follow [23839](#phase-23839) / [23840](#phase-23840)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.013994863133901 | 48 | Cross-fitted calibration. N=556, baseline 0.2480258479, candidate 0.2340309848. |
| Evaluation Brier loss | pass | 0.01156146299752 | 68 | Evaluation. N=569, baseline 0.2427650088, candidate 0.2312035458. |
| Evaluation squared angular loss | pass | 0.027686755958557 | 68 | Evaluation angular loss. N=569, baseline 0.6030886432, candidate 0.5754018873. |
| Weakest evaluation block, Brier loss | pass | 0.00048153566119696 | 68 | Four block gains 0.0004815357, 0.02396777, 0.005136553, 0.01099637. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2480258479, candidate 0.2340309848. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0004815357, 0.02396777, 0.005136553, 0.01099637. Score 0.00048153566119696. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23839 and 23840. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23839

Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23838](#phase-23838) · [Earlier phase 20839](../../question_series/browse/water_compression.md#phase-20839) (four_fail) · Follow [23841](#phase-23841)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.18954248366013 | 68 | Clue absent 51/108, present 45/68; direction +1. |
| Evaluation rate difference | pass | 0.27096587622903 | 76 | Clue absent 40/91, present 54/76; direction +1. |
| Matched evaluation difference | pass | 0.28028660528661 | 161 | Matched 161/167 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.25780798149219 | 76 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 51/108, present 45/68; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.25780798149219. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23841. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23840

Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23838](#phase-23838) · [Earlier phase 20840](../../question_series/browse/water_sphere.md#phase-20840) (four_pass) · Follow [23842](#phase-23842)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.27955982869622 | 161 | Clue absent 68/219, present 95/161; direction +1. |
| Evaluation rate difference | pass | 0.21013603226695 | 179 | Clue absent 69/223, present 93/179; direction +1. |
| Matched evaluation difference | pass | 0.19825245248974 | 402 | Matched 402/402 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.20454944008818 | 179 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 68/219, present 95/161; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.20454944008818. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23842. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23841

Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23839](#phase-23839) · [Earlier phase 20841](../../question_series/browse/water_erasure.md#phase-20841) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0011614633248118 | 22 | Ordinary brier. N=167, baseline 0.2357840254, candidate 0.2369454887. |
| Ordinary midpoint, log loss | fail | -0.0022975063175789 | 22 | Ordinary log. N=167, baseline 0.6643591854, candidate 0.6666566917. |
| Sphere midpoint, Brier loss | fail | -0.0011476567639809 | 22 | Sphere brier. N=167, baseline 0.2357166623, candidate 0.2368643191. |
| Sphere midpoint, log loss | fail | -0.0022662480744223 | 22 | Sphere log. N=167, baseline 0.6642183747, candidate 0.6664846228. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=167, baseline 0.2357840254, candidate 0.2369454887. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=167, baseline 0.6642183747, candidate 0.6664846228. Score -0.0022662480744223. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23842

Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23840](#phase-23840) · [Earlier phase 20842](../../question_series/browse/water_overlap.md#phase-20842) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0011980953084547 | 64 | Ordinary brier. N=402, baseline 0.2317804559, candidate 0.2329785512. |
| Ordinary midpoint, log loss | fail | -0.0025600601260237 | 64 | Ordinary log. N=402, baseline 0.6560827471, candidate 0.6586428073. |
| Sphere midpoint, Brier loss | fail | -0.0012348284023925 | 64 | Sphere brier. N=402, baseline 0.2317139564, candidate 0.2329487848. |
| Sphere midpoint, log loss | fail | -0.0026395585857443 | 64 | Sphere log. N=402, baseline 0.655940228, candidate 0.6585797866. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [at least two current cone waters] with [shell angular spread above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=402, baseline 0.2317804559, candidate 0.2329785512. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=402, baseline 0.655940228, candidate 0.6585797866. Score -0.0026395585857443. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23843

Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20843](../../question_series/browse/water_enrichment.md#phase-20843) · [Earlier phase 20843](../../question_series/browse/water_enrichment.md#phase-20843) (four_fail) · Follow [23844](#phase-23844) / [23845](#phase-23845)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.012666755054296 | 58 | Cross-fitted calibration. N=556, baseline 0.2460857999, candidate 0.2334190448. |
| Evaluation Brier loss | pass | 0.0037844983747969 | 83 | Evaluation. N=569, baseline 0.2391385854, candidate 0.235354087. |
| Evaluation squared angular loss | pass | 0.01415659289752 | 83 | Evaluation angular loss. N=569, baseline 0.5960990419, candidate 0.581942449. |
| Weakest evaluation block, Brier loss | fail | -0.0074516147993498 | 83 | Four block gains 0.01649524, -0.007451615, 0.006386791, 0.004774641. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2460857999, candidate 0.2334190448. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.01649524, -0.007451615, 0.006386791, 0.004774641. Score -0.0074516147993498. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23844 and 23845. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23844

Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23843](#phase-23843) · [Earlier phase 20844](../../question_series/browse/water_compression.md#phase-20844) (mixed) · Follow [23846](#phase-23846)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.041308089500861 | 83 | Clue absent 76/133, present 44/83; direction -1. |
| Evaluation rate difference | fail | -0.23173940658742 | 103 | Clue absent 50/107, present 72/103; direction -1. |
| Matched evaluation difference | fail | -0.21481481481481 | 210 | Matched 210/210 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.2414481444515 | 103 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 76/133, present 44/83; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.2414481444515. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23846. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23845

Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23843](#phase-23843) · [Earlier phase 20845](../../question_series/browse/water_sphere.md#phase-20845) (mixed) · Follow [23847](#phase-23847)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.29635644682954 | 146 | Clue absent 90/194, present 111/146; direction +1. |
| Evaluation rate difference | pass | 0.212020086448 | 152 | Clue absent 110/207, present 113/152; direction +1. |
| Matched evaluation difference | pass | 0.21677078956478 | 359 | Matched 359/359 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.20544113907958 | 152 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 90/194, present 111/146; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.20544113907958. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23847. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23846

Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23844](#phase-23844) · [Earlier phase 20846](../../question_series/browse/water_erasure.md#phase-20846) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00028948632464409 | 74 | Ordinary brier. N=210, baseline 0.2467154041, candidate 0.2464259178. |
| Ordinary midpoint, log loss | pass | 0.00060432308982628 | 74 | Ordinary log. N=210, baseline 0.6865994089, candidate 0.6859950858. |
| Sphere midpoint, Brier loss | pass | 0.00029082694267951 | 74 | Sphere brier. N=210, baseline 0.24671402, candidate 0.2464231931. |
| Sphere midpoint, log loss | pass | 0.00060696694333151 | 74 | Sphere log. N=210, baseline 0.6865966341, candidate 0.6859896672. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=210, baseline 0.2467154041, candidate 0.2464259178. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [shell angular spread above the calibration median]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=210, baseline 0.6865966341, candidate 0.6859896672. Score 0.00060696694333151. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23847

Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23845](#phase-23845) · [Earlier phase 20847](../../question_series/browse/water_overlap.md#phase-20847) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.013997131829112 | 51 | Ordinary brier. N=359, baseline 0.2263514138, candidate 0.2123542819. |
| Ordinary midpoint, log loss | pass | 0.032385938410742 | 51 | Ordinary log. N=359, baseline 0.6444020228, candidate 0.6120160844. |
| Sphere midpoint, Brier loss | pass | 0.01546853394107 | 51 | Sphere brier. N=359, baseline 0.2261865171, candidate 0.2107179832. |
| Sphere midpoint, log loss | pass | 0.036695551416448 | 51 | Sphere log. N=359, baseline 0.644025776, candidate 0.6073302245. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=359, baseline 0.2263514138, candidate 0.2123542819. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=359, baseline 0.644025776, candidate 0.6073302245. Score 0.036695551416448. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23848

Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20848](../../question_series/browse/water_enrichment.md#phase-20848) · [Earlier phase 20848](../../question_series/browse/water_enrichment.md#phase-20848) (mixed) · Follow [23849](#phase-23849) / [23850](#phase-23850)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.013682770223972 | 58 | Cross-fitted calibration. N=556, baseline 0.248863877, candidate 0.2351811068. |
| Evaluation Brier loss | pass | 0.014036449011896 | 83 | Evaluation. N=569, baseline 0.2500327542, candidate 0.2359963052. |
| Evaluation squared angular loss | pass | 0.029933271970099 | 83 | Evaluation angular loss. N=569, baseline 0.6157357901, candidate 0.5858025181. |
| Weakest evaluation block, Brier loss | pass | 0.0046354348383524 | 83 | Four block gains 0.004635435, 0.02461164, 0.007187138, 0.01443531. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.248863877, candidate 0.2351811068. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.004635435, 0.02461164, 0.007187138, 0.01443531. Score 0.0046354348383524. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23849 and 23850. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23849

Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23848](#phase-23848) · [Earlier phase 20849](../../question_series/browse/water_compression.md#phase-20849) (incomplete) · Follow [23851](#phase-23851)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.22791919557931 | 83 | Clue absent 45/133, present 47/83; direction +1. |
| Evaluation rate difference | pass | 0.11341983486072 | 103 | Clue absent 45/107, present 55/103; direction +1. |
| Matched evaluation difference | pass | 0.11919191919192 | 210 | Matched 210/210 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.10371109699664 | 103 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 45/133, present 47/83; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.10371109699664. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23851. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23850

Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23848](#phase-23848) · [Earlier phase 20850](../../question_series/browse/water_sphere.md#phase-20850) (four_fail) · Follow [23852](#phase-23852)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25554300240079 | 146 | Clue absent 74/194, present 93/146; direction +1. |
| Evaluation rate difference | pass | 0.29608441393338 | 152 | Clue absent 64/207, present 92/152; direction +1. |
| Matched evaluation difference | pass | 0.29592694228947 | 359 | Matched 359/359 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.28950546656496 | 152 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 74/194, present 93/146; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.28950546656496. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23852. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23851

Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23849](#phase-23849) · [Earlier phase 20851](../../question_series/browse/water_erasure.md#phase-20851) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0024176169412663 | 31 | Ordinary brier. N=210, baseline 0.2476528688, candidate 0.2452352519. |
| Ordinary midpoint, log loss | pass | 0.0049791011052438 | 31 | Ordinary log. N=210, baseline 0.6884922143, candidate 0.6835131132. |
| Sphere midpoint, Brier loss | pass | 0.0023906529711127 | 31 | Sphere brier. N=210, baseline 0.2476724858, candidate 0.2452818328. |
| Sphere midpoint, log loss | pass | 0.0049149643420356 | 31 | Sphere log. N=210, baseline 0.6885335576, candidate 0.6836185933. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=210, baseline 0.2476528688, candidate 0.2452352519. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=210, baseline 0.6885335576, candidate 0.6836185933. Score 0.0049149643420356. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23852

Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23850](#phase-23850) · [Earlier phase 20852](../../question_series/browse/water_overlap.md#phase-20852) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.010121539725683 | 51 | Ordinary brier. N=359, baseline 0.234412641, candidate 0.2242911013. |
| Ordinary midpoint, log loss | pass | 0.021180550455038 | 51 | Ordinary log. N=359, baseline 0.6618254856, candidate 0.6406449352. |
| Sphere midpoint, Brier loss | pass | 0.010716101840676 | 51 | Sphere brier. N=359, baseline 0.2343316895, candidate 0.2236155876. |
| Sphere midpoint, log loss | pass | 0.022493647374334 | 51 | Sphere log. N=359, baseline 0.6616609125, candidate 0.6391672651. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=359, baseline 0.234412641, candidate 0.2242911013. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=359, baseline 0.6616609125, candidate 0.6391672651. Score 0.022493647374334. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23853

Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20853](../../question_series/browse/water_enrichment.md#phase-20853) · [Earlier phase 20853](../../question_series/browse/water_enrichment.md#phase-20853) (four_pass) · Follow [23854](#phase-23854) / [23855](#phase-23855)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0055032561258196 | 79 | Cross-fitted calibration. N=556, baseline 0.2458209032, candidate 0.2403176471. |
| Evaluation Brier loss | pass | 0.012054893375015 | 110 | Evaluation. N=569, baseline 0.2401286495, candidate 0.2280737562. |
| Evaluation squared angular loss | pass | 0.024327590834452 | 110 | Evaluation angular loss. N=569, baseline 0.5974810173, candidate 0.5731534265. |
| Weakest evaluation block, Brier loss | pass | 0.0042063791517604 | 109 | Four block gains 0.02415819, 0.004206379, 0.01259746, 0.01160356. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2458209032, candidate 0.2403176471. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02415819, 0.004206379, 0.01259746, 0.01160356. Score 0.0042063791517604. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23854 and 23855. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23854

Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23853](#phase-23853) · [Earlier phase 20854](../../question_series/browse/water_compression.md#phase-20854) (incomplete) · Follow [23856](#phase-23856)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.21072261072261 | 110 | Clue absent 82/156, present 81/110; direction +1. |
| Evaluation rate difference | pass | 0.29346694429984 | 113 | Clue absent 66/136, present 88/113; direction +1. |
| Matched evaluation difference | pass | 0.30437129242439 | 249 | Matched 249/249 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.28461738677772 | 113 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 82/156, present 81/110; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.28461738677772. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23856. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23855

Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23853](#phase-23853) · [Earlier phase 20855](../../question_series/browse/water_sphere.md#phase-20855) (mixed) · Follow [23857](#phase-23857)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13062066932036 | 119 | Clue absent 84/171, present 74/119; direction +1. |
| Evaluation rate difference | pass | 0.15500870390885 | 142 | Clue absent 94/178, present 97/142; direction +1. |
| Matched evaluation difference | pass | 0.15361526028808 | 320 | Matched 320/320 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.14796645038772 | 142 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 84/171, present 74/119; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.14796645038772. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23857. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23856

Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23854](#phase-23854) · [Earlier phase 20856](../../question_series/browse/water_erasure.md#phase-20856) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.012462495810112 | 42 | Ordinary brier. N=249, baseline 0.2234840758, candidate 0.21102158. |
| Ordinary midpoint, log loss | pass | 0.028495221295077 | 42 | Ordinary log. N=249, baseline 0.6381723573, candidate 0.609677136. |
| Sphere midpoint, Brier loss | pass | 0.013357324756341 | 42 | Sphere brier. N=249, baseline 0.2233673274, candidate 0.2100100027. |
| Sphere midpoint, log loss | pass | 0.03095130415179 | 42 | Sphere log. N=249, baseline 0.6379008907, candidate 0.6069495866. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=249, baseline 0.2234840758, candidate 0.21102158. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=249, baseline 0.6379008907, candidate 0.6069495866. Score 0.03095130415179. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23857

Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23855](#phase-23855) · [Earlier phase 20857](../../question_series/browse/water_overlap.md#phase-20857) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.019451497776342 | 58 | Ordinary brier. N=320, baseline 0.2392094161, candidate 0.2197579183. |
| Ordinary midpoint, log loss | pass | 0.04173856400898 | 58 | Ordinary log. N=320, baseline 0.6714008654, candidate 0.6296623014. |
| Sphere midpoint, Brier loss | pass | 0.020756821873017 | 58 | Sphere brier. N=320, baseline 0.2391870766, candidate 0.2184302547. |
| Sphere midpoint, log loss | pass | 0.044962098403687 | 58 | Sphere log. N=320, baseline 0.6713549397, candidate 0.6263928413. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=320, baseline 0.2392094161, candidate 0.2197579183. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=320, baseline 0.6713549397, candidate 0.6263928413. Score 0.044962098403687. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23858

Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20858](../../question_series/browse/water_enrichment.md#phase-20858) · [Earlier phase 20858](../../question_series/browse/water_enrichment.md#phase-20858) (four_pass) · Follow [23859](#phase-23859) / [23860](#phase-23860)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.015106550179287 | 79 | Cross-fitted calibration. N=556, baseline 0.2497292335, candidate 0.2346226833. |
| Evaluation Brier loss | pass | 0.012210732059604 | 110 | Evaluation. N=569, baseline 0.2465840619, candidate 0.2343733298. |
| Evaluation squared angular loss | pass | 0.02814397136143 | 110 | Evaluation angular loss. N=569, baseline 0.6106461203, candidate 0.5825021489. |
| Weakest evaluation block, Brier loss | pass | 0.0012836619940255 | 109 | Four block gains 0.001283662, 0.02375748, 0.004141129, 0.01344482. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2497292335, candidate 0.2346226833. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.001283662, 0.02375748, 0.004141129, 0.01344482. Score 0.0012836619940255. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23859 and 23860. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23859

Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23858](#phase-23858) · [Earlier phase 20859](../../question_series/browse/water_compression.md#phase-20859) (mixed) · Follow [23861](#phase-23861)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.2025641025641 | 110 | Clue absent 62/156, present 66/110; direction +1. |
| Evaluation rate difference | pass | 0.21505726184279 | 113 | Clue absent 55/136, present 70/113; direction +1. |
| Matched evaluation difference | pass | 0.2041573470777 | 249 | Matched 249/249 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.20620770432067 | 113 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 62/156, present 66/110; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.20620770432067. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23861. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23860

Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23858](#phase-23858) · [Earlier phase 20860](../../question_series/browse/water_sphere.md#phase-20860) (mixed) · Follow [23862](#phase-23862)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.28851540616246 | 119 | Clue absent 57/171, present 74/119; direction +1. |
| Evaluation rate difference | pass | 0.23888273460991 | 142 | Clue absent 54/178, present 77/142; direction +1. |
| Matched evaluation difference | pass | 0.24216027565139 | 320 | Matched 320/320 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.23184048108878 | 142 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 57/171, present 74/119; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.23184048108878. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23862. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23861

Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23859](#phase-23859) · [Earlier phase 20861](../../question_series/browse/water_erasure.md#phase-20861) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.001090326368126 | 53 | Ordinary brier. N=249, baseline 0.2420642069, candidate 0.2431545332. |
| Ordinary midpoint, log loss | fail | -0.0021868749158134 | 53 | Ordinary log. N=249, baseline 0.6772290672, candidate 0.6794159421. |
| Sphere midpoint, Brier loss | fail | -0.0010836935774352 | 53 | Sphere brier. N=249, baseline 0.2420356452, candidate 0.2431193388. |
| Sphere midpoint, log loss | fail | -0.0021731270205479 | 53 | Sphere log. N=249, baseline 0.6771714346, candidate 0.6793445616. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=249, baseline 0.2420642069, candidate 0.2431545332. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=249, baseline 0.6771714346, candidate 0.6793445616. Score -0.0021731270205479. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23862

Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23860](#phase-23860) · [Earlier phase 20862](../../question_series/browse/water_overlap.md#phase-20862) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0064489403082336 | 58 | Ordinary brier. N=320, baseline 0.2321950024, candidate 0.2257460621. |
| Ordinary midpoint, log loss | pass | 0.013907071005303 | 58 | Ordinary log. N=320, baseline 0.6571023603, candidate 0.6431952893. |
| Sphere midpoint, Brier loss | pass | 0.0068461854128659 | 58 | Sphere brier. N=320, baseline 0.2321144677, candidate 0.2252682823. |
| Sphere midpoint, log loss | pass | 0.014826372815553 | 58 | Sphere log. N=320, baseline 0.656933744, candidate 0.6421073712. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=320, baseline 0.2321950024, candidate 0.2257460621. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=320, baseline 0.656933744, candidate 0.6421073712. Score 0.014826372815553. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23863

Water exchange around an ion pair · replacement of at least one water beyond net count change · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20863](../../question_series/browse/water_enrichment.md#phase-20863) · [Earlier phase 20863](../../question_series/browse/water_enrichment.md#phase-20863) (four_pass) · Follow [23864](#phase-23864) / [23865](#phase-23865)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.013526570088442 | 34 | Cross-fitted calibration. N=556, baseline 0.2459318243, candidate 0.2324052542. |
| Evaluation Brier loss | pass | 0.010621712607199 | 55 | Evaluation. N=569, baseline 0.2382185622, candidate 0.2275968495. |
| Evaluation squared angular loss | pass | 0.026193305092295 | 55 | Evaluation angular loss. N=569, baseline 0.5946270842, candidate 0.5684337791. |
| Weakest evaluation block, Brier loss | pass | 0.0081590347927079 | 55 | Four block gains 0.01706018, 0.008650851, 0.01114533, 0.008159035. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2459318243, candidate 0.2324052542. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01706018, 0.008650851, 0.01114533, 0.008159035. Score 0.0081590347927079. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23864 and 23865. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23864

Water exchange around an ion pair · replacement of at least one water beyond net count change · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23863](#phase-23863) · [Earlier phase 20864](../../question_series/browse/water_compression.md#phase-20864) (mixed) · Follow [23866](#phase-23866)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.47199017199017 | 55 | Clue absent 31/74, present 49/55; direction +1. |
| Evaluation rate difference | pass | 0.36031746031746 | 54 | Clue absent 37/70, present 48/54; direction +1. |
| Matched evaluation difference | pass | 0.39587912087912 | 116 | Matched 116/124 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.34179894179894 | 54 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 31/74, present 49/55; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.34179894179894. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23866. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23865

Water exchange around an ion pair · replacement of at least one water beyond net count change · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23863](#phase-23863) · [Earlier phase 20865](../../question_series/browse/water_sphere.md#phase-20865) (mixed) · Follow [23867](#phase-23867)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.075598564354187 | 174 | Clue absent 135/253, present 106/174; direction +1. |
| Evaluation rate difference | pass | 0.17749367914526 | 201 | Clue absent 123/244, present 137/201; direction +1. |
| Matched evaluation difference | pass | 0.17684132066316 | 445 | Matched 445/445 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.17251855476715 | 201 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 135/253, present 106/174; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.17251855476715. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23867. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 23866

Water exchange around an ion pair · replacement of at least one water beyond net count change · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23864](#phase-23864) · [Earlier phase 20866](../../question_series/browse/water_erasure.md#phase-20866) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 124 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 124 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 124 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 124 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 124 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 124 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23867

Water exchange around an ion pair · replacement of at least one water beyond net count change · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23865](#phase-23865) · [Earlier phase 20867](../../question_series/browse/water_overlap.md#phase-20867) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0019672482524921 | 174 | Ordinary brier. N=445, baseline 0.2402866282, candidate 0.2422538765. |
| Ordinary midpoint, log loss | fail | -0.0040181414735554 | 174 | Ordinary log. N=445, baseline 0.673546968, candidate 0.6775651095. |
| Sphere midpoint, Brier loss | fail | -0.001972673070023 | 174 | Sphere brier. N=445, baseline 0.240280247, candidate 0.24225292. |
| Sphere midpoint, log loss | fail | -0.0040293814495422 | 174 | Sphere log. N=445, baseline 0.6735337635, candidate 0.677563145. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=445, baseline 0.2402866282, candidate 0.2422538765. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=445, baseline 0.6735337635, candidate 0.677563145. Score -0.0040293814495422. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23868

Water exchange around an ion pair · retention of at least one original water · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20868](../../question_series/browse/water_enrichment.md#phase-20868) · [Earlier phase 20868](../../question_series/browse/water_enrichment.md#phase-20868) (mixed) · Follow [23869](#phase-23869) / [23870](#phase-23870)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.014999513438836 | 34 | Cross-fitted calibration. N=556, baseline 0.2491690139, candidate 0.2341695004. |
| Evaluation Brier loss | pass | 0.01210377990428 | 55 | Evaluation. N=569, baseline 0.2472183838, candidate 0.2351146039. |
| Evaluation squared angular loss | pass | 0.027387936221393 | 55 | Evaluation angular loss. N=569, baseline 0.6107879235, candidate 0.5833999872. |
| Weakest evaluation block, Brier loss | pass | 0.0012768263626885 | 55 | Four block gains 0.001276826, 0.02463212, 0.004328701, 0.01216094. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2491690139, candidate 0.2341695004. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.001276826, 0.02463212, 0.004328701, 0.01216094. Score 0.0012768263626885. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23869 and 23870. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23869

Water exchange around an ion pair · retention of at least one original water · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23868](#phase-23868) · [Earlier phase 20869](../../question_series/browse/water_compression.md#phase-20869) (mixed) · Follow [23871](#phase-23871)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.195085995086 | 55 | Clue absent 34/74, present 36/55; direction +1. |
| Evaluation rate difference | pass | 0.2952380952381 | 54 | Clue absent 26/70, present 36/54; direction +1. |
| Matched evaluation difference | pass | 0.29510989010989 | 116 | Matched 116/124 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.27671957671958 | 54 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 34/74, present 36/55; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.27671957671958. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23871. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23870

Water exchange around an ion pair · retention of at least one original water · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23868](#phase-23868) · [Earlier phase 20870](../../question_series/browse/water_sphere.md#phase-20870) (mixed) · Follow [23872](#phase-23872)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.26173276997865 | 174 | Clue absent 85/253, present 104/174; direction +1. |
| Evaluation rate difference | pass | 0.21207487154392 | 201 | Clue absent 83/244, present 111/201; direction +1. |
| Matched evaluation difference | pass | 0.20478473208358 | 445 | Matched 445/445 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.20709974716581 | 201 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 85/253, present 104/174; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.20709974716581. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23872. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23871

Water exchange around an ion pair · retention of at least one original water · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23869](#phase-23869) · [Earlier phase 20871](../../question_series/browse/water_erasure.md#phase-20871) (mixed)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 2 | Ordinary brier. Scored 124 cases, minimum required support 2. |
| Ordinary midpoint, log loss | insufficient | — | 2 | Ordinary log. Scored 124 cases, minimum required support 2. |
| Sphere midpoint, Brier loss | insufficient | — | 2 | Sphere brier. Scored 124 cases, minimum required support 2. |
| Sphere midpoint, log loss | insufficient | — | 2 | Sphere log. Scored 124 cases, minimum required support 2. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 124 cases, minimum required support 2. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 124 cases, minimum required support 2. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23872

Water exchange around an ion pair · retention of at least one original water · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23870](#phase-23870) · [Earlier phase 20872](../../question_series/browse/water_overlap.md#phase-20872) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0054083601553744 | 80 | Ordinary brier. N=445, baseline 0.2365748923, candidate 0.2311665321. |
| Ordinary midpoint, log loss | pass | 0.011419327188996 | 80 | Ordinary log. N=445, baseline 0.6659855253, candidate 0.6545661982. |
| Sphere midpoint, Brier loss | pass | 0.0056184980500828 | 80 | Sphere brier. N=445, baseline 0.2365322697, candidate 0.2309137716. |
| Sphere midpoint, log loss | pass | 0.011890582515236 | 80 | Sphere log. N=445, baseline 0.6658965938, candidate 0.6540060113. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=445, baseline 0.2365748923, candidate 0.2311665321. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=445, baseline 0.6658965938, candidate 0.6540060113. Score 0.011890582515236. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
