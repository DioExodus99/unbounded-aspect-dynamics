# Water exchange around an ion pair · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 23523

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20523](../../question_series/browse/water_enrichment.md#phase-20523) · [Earlier phase 20523](../../question_series/browse/water_enrichment.md#phase-20523) (four_pass) · Follow [23524](#phase-23524) / [23525](#phase-23525)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.024373769437581 | 59 | Cross-fitted calibration. N=556, baseline 0.2445912296, candidate 0.2202174601. |
| Evaluation Brier loss | pass | 0.0098366253239083 | 87 | Evaluation. N=569, baseline 0.2365271537, candidate 0.2266905284. |
| Evaluation squared angular loss | pass | 0.03355439929963 | 87 | Evaluation angular loss. N=569, baseline 0.5912770519, candidate 0.5577226526. |
| Weakest evaluation block, Brier loss | pass | 0.00095301912847118 | 87 | Four block gains 0.02701192, 0.01026336, 0.006669558, 0.0009530191. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2445912296, candidate 0.2202174601. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02701192, 0.01026336, 0.006669558, 0.0009530191. Score 0.00095301912847118. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23524 and 23525. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23524

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23523](#phase-23523) · [Earlier phase 20524](../../question_series/browse/water_compression.md#phase-20524) (mixed) · Follow [23526](#phase-23526)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.52586206896552 | 87 | Clue absent 47/116, present 81/87; direction +1. |
| Evaluation rate difference | pass | 0.38672566371681 | 90 | Clue absent 58/113, present 81/90; direction +1. |
| Matched evaluation difference | pass | 0.38691399202763 | 199 | Matched 199/203 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.3756145526057 | 90 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 47/116, present 81/87; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.3756145526057. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23526. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23525

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23523](#phase-23523) · [Earlier phase 20525](../../question_series/browse/water_sphere.md#phase-20525) (mixed) · Follow [23527](#phase-23527)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.042854282090648 | 142 | Clue absent 119/211, present 74/142; direction -1. |
| Evaluation rate difference | fail | -0.12284034373587 | 165 | Clue absent 102/201, present 104/165; direction -1. |
| Matched evaluation difference | fail | -0.11802619136827 | 366 | Matched 366/366 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.12890094979647 | 165 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 119/211, present 74/142; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.12890094979647. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23527. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23526

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23524](#phase-23524) · [Earlier phase 20526](../../question_series/browse/water_erasure.md#phase-20526) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00047946095055981 | 22 | Ordinary brier. N=203, baseline 0.1855748282, candidate 0.1860542891. |
| Ordinary midpoint, log loss | fail | -0.0011629276130521 | 22 | Ordinary log. N=203, baseline 0.5525544133, candidate 0.553717341. |
| Sphere midpoint, Brier loss | fail | -0.0005713197167348 | 22 | Sphere brier. N=203, baseline 0.1834830512, candidate 0.1840543709. |
| Sphere midpoint, log loss | fail | -0.0014506061202592 | 22 | Sphere log. N=203, baseline 0.54628077, candidate 0.5477313762. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=203, baseline 0.1855748282, candidate 0.1860542891. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=203, baseline 0.54628077, candidate 0.5477313762. Score -0.0014506061202592. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23527

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23525](#phase-23525) · [Earlier phase 20527](../../question_series/browse/water_overlap.md#phase-20527) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0024353562228889 | 111 | Ordinary brier. N=366, baseline 0.2477624844, candidate 0.2453271282. |
| Ordinary midpoint, log loss | pass | 0.0049089269393994 | 111 | Ordinary log. N=366, baseline 0.688679171, candidate 0.6837702441. |
| Sphere midpoint, Brier loss | pass | 0.002434758856424 | 111 | Sphere brier. N=366, baseline 0.2477619396, candidate 0.2453271808. |
| Sphere midpoint, log loss | pass | 0.0049077394447853 | 111 | Sphere log. N=366, baseline 0.6886780831, candidate 0.6837703436. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=366, baseline 0.2477624844, candidate 0.2453271282. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [six or more waters in the full shell]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=366, baseline 0.6886780831, candidate 0.6837703436. Score 0.0049077394447853. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23528

Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20528](../../question_series/browse/water_enrichment.md#phase-20528) · [Earlier phase 20528](../../question_series/browse/water_enrichment.md#phase-20528) (four_pass) · Follow [23529](#phase-23529) / [23530](#phase-23530)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.014037012829835 | 59 | Cross-fitted calibration. N=556, baseline 0.2425247626, candidate 0.2284877498. |
| Evaluation Brier loss | pass | 0.012173651921986 | 87 | Evaluation. N=569, baseline 0.2468820953, candidate 0.2347084434. |
| Evaluation squared angular loss | pass | 0.027074108328174 | 87 | Evaluation angular loss. N=569, baseline 0.6072733002, candidate 0.5801991918. |
| Weakest evaluation block, Brier loss | pass | 0.00027207338629046 | 87 | Four block gains 0.0002720734, 0.02346926, 0.005617563, 0.01324294. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2425247626, candidate 0.2284877498. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0002720734, 0.02346926, 0.005617563, 0.01324294. Score 0.00027207338629046. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23529 and 23530. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23529

Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23528](#phase-23528) · [Earlier phase 20529](../../question_series/browse/water_compression.md#phase-20529) (four_fail) · Follow [23531](#phase-23531)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.2183908045977 | 87 | Clue absent 56/116, present 61/87; direction +1. |
| Evaluation rate difference | pass | 0.33716814159292 | 90 | Clue absent 41/113, present 63/90; direction +1. |
| Matched evaluation difference | pass | 0.3380488522534 | 199 | Matched 199/203 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.32605703048181 | 90 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 56/116, present 61/87; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.32605703048181. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23531. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23530

Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23528](#phase-23528) · [Earlier phase 20530](../../question_series/browse/water_sphere.md#phase-20530) (mixed) · Follow [23532](#phase-23532)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25775982911688 | 142 | Clue absent 63/211, present 79/142; direction +1. |
| Evaluation rate difference | pass | 0.17078245137947 | 165 | Clue absent 68/201, present 84/165; direction +1. |
| Matched evaluation difference | pass | 0.166358900248 | 366 | Matched 366/366 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.16472184531886 | 165 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 63/211, present 79/142; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.16472184531886. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23532. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23531

Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23529](#phase-23529) · [Earlier phase 20531](../../question_series/browse/water_erasure.md#phase-20531) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00051597105647344 | 41 | Ordinary brier. N=203, baseline 0.2389809805, candidate 0.2384650095. |
| Ordinary midpoint, log loss | pass | 0.001013157245097 | 41 | Ordinary log. N=203, baseline 0.6705013684, candidate 0.6694882112. |
| Sphere midpoint, Brier loss | pass | 0.00051338433345563 | 41 | Sphere brier. N=203, baseline 0.2389423218, candidate 0.2384289375. |
| Sphere midpoint, log loss | pass | 0.0010069830267097 | 41 | Sphere log. N=203, baseline 0.6704139023, candidate 0.6694069193. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=203, baseline 0.2389809805, candidate 0.2384650095. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [shell angular spread above the calibration median]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=203, baseline 0.6704139023, candidate 0.6694069193. Score 0.0010069830267097. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23532

Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23530](#phase-23530) · [Earlier phase 20532](../../question_series/browse/water_overlap.md#phase-20532) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00056103635921151 | 70 | Ordinary brier. N=366, baseline 0.2360954677, candidate 0.2355344314. |
| Ordinary midpoint, log loss | pass | 0.001258209411782 | 70 | Ordinary log. N=366, baseline 0.6648344021, candidate 0.6635761927. |
| Sphere midpoint, Brier loss | pass | 0.00058625264199419 | 70 | Sphere brier. N=366, baseline 0.236090374, candidate 0.2355041213. |
| Sphere midpoint, log loss | pass | 0.0013155176757139 | 70 | Sphere log. N=366, baseline 0.6648219197, candidate 0.6635064021. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=366, baseline 0.2360954677, candidate 0.2355344314. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [shell angular spread above the calibration median]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=366, baseline 0.6648219197, candidate 0.6635064021. Score 0.0013155176757139. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23533

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20533](../../question_series/browse/water_enrichment.md#phase-20533) · [Earlier phase 20533](../../question_series/browse/water_enrichment.md#phase-20533) (four_pass) · Follow [23534](#phase-23534) / [23535](#phase-23535)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.014382513607288 | 37 | Cross-fitted calibration. N=556, baseline 0.246422038, candidate 0.2320395244. |
| Evaluation Brier loss | pass | 0.015657382214535 | 58 | Evaluation. N=569, baseline 0.2389934961, candidate 0.2233361138. |
| Evaluation squared angular loss | pass | 0.036754648850093 | 58 | Evaluation angular loss. N=569, baseline 0.5960365083, candidate 0.5592818594. |
| Weakest evaluation block, Brier loss | pass | 0.005523175405112 | 58 | Four block gains 0.03759438, 0.005523175, 0.01518863, 0.01196241. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.246422038, candidate 0.2320395244. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03759438, 0.005523175, 0.01518863, 0.01196241. Score 0.005523175405112. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23534 and 23535. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23534

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23533](#phase-23533) · [Earlier phase 20534](../../question_series/browse/water_compression.md#phase-20534) (mixed) · Follow [23536](#phase-23536)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.47701149425287 | 58 | Clue absent 35/87, present 51/58; direction +1. |
| Evaluation rate difference | pass | 0.43918339337794 | 67 | Clue absent 41/87, present 61/67; direction +1. |
| Matched evaluation difference | pass | 0.43412243412243 | 154 | Matched 154/154 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.42425802024361 | 67 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 35/87, present 51/58; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.42425802024361. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23536. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23535

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23533](#phase-23533) · [Earlier phase 20535](../../question_series/browse/water_sphere.md#phase-20535) (mixed) · Follow [23537](#phase-23537)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.062353801169591 | 171 | Clue absent 131/240, present 104/171; direction +1. |
| Evaluation rate difference | pass | 0.13534539319524 | 188 | Clue absent 119/227, present 124/188; direction +1. |
| Matched evaluation difference | pass | 0.13791151224662 | 415 | Matched 415/415 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13002624425907 | 188 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 131/240, present 104/171; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13002624425907. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23537. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 23536

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23534](#phase-23534) · [Earlier phase 20536](../../question_series/browse/water_erasure.md#phase-20536) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0033012446675334 | 28 | Ordinary brier. N=154, baseline 0.1903908415, candidate 0.1936920861. |
| Ordinary midpoint, log loss | fail | -0.0078685523510633 | 28 | Ordinary log. N=154, baseline 0.5660648333, candidate 0.5739333856. |
| Sphere midpoint, Brier loss | fail | -0.0037491476914 | 28 | Sphere brier. N=154, baseline 0.1884395176, candidate 0.1921886653. |
| Sphere midpoint, log loss | fail | -0.0090372009229617 | 28 | Sphere log. N=154, baseline 0.5610045862, candidate 0.5700417871. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=154, baseline 0.1903908415, candidate 0.1936920861. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=154, baseline 0.5610045862, candidate 0.5700417871. Score -0.0090372009229617. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23537

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23535](#phase-23535) · [Earlier phase 20537](../../question_series/browse/water_overlap.md#phase-20537) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -6.6622173168357e-05 | 92 | Ordinary brier. N=415, baseline 0.2410098317, candidate 0.2410764539. |
| Ordinary midpoint, log loss | fail | -0.0001578739107132 | 92 | Ordinary log. N=415, baseline 0.6750152014, candidate 0.6751730753. |
| Sphere midpoint, Brier loss | fail | -6.8130611647788e-05 | 92 | Sphere brier. N=415, baseline 0.2410067895, candidate 0.2410749201. |
| Sphere midpoint, log loss | fail | -0.00016100757336646 | 92 | Sphere log. N=415, baseline 0.675008886, candidate 0.6751698936. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=415, baseline 0.2410098317, candidate 0.2410764539. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [six or more waters in the full shell]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=415, baseline 0.675008886, candidate 0.6751698936. Score -0.00016100757336646. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23538

Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20538](../../question_series/browse/water_enrichment.md#phase-20538) · [Earlier phase 20538](../../question_series/browse/water_enrichment.md#phase-20538) (four_pass) · Follow [23539](#phase-23539) / [23540](#phase-23540)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.014550001765477 | 37 | Cross-fitted calibration. N=556, baseline 0.2493710299, candidate 0.2348210281. |
| Evaluation Brier loss | pass | 0.012610352348455 | 58 | Evaluation. N=569, baseline 0.248101556, candidate 0.2354912037. |
| Evaluation squared angular loss | pass | 0.028318785440203 | 58 | Evaluation angular loss. N=569, baseline 0.6117323881, candidate 0.5834136027. |
| Weakest evaluation block, Brier loss | pass | 0.0019041496766706 | 58 | Four block gains 0.00190415, 0.02389311, 0.004504507, 0.01397997. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2493710299, candidate 0.2348210281. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.00190415, 0.02389311, 0.004504507, 0.01397997. Score 0.0019041496766706. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23539 and 23540. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23539

Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23538](#phase-23538) · [Earlier phase 20539](../../question_series/browse/water_compression.md#phase-20539) (four_fail) · Follow [23541](#phase-23541)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25862068965517 | 58 | Clue absent 39/87, present 41/58; direction +1. |
| Evaluation rate difference | pass | 0.19471607479842 | 67 | Clue absent 35/87, present 40/67; direction +1. |
| Matched evaluation difference | pass | 0.21356681356681 | 154 | Matched 154/154 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.17979070166409 | 67 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 39/87, present 41/58; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.17979070166409. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23541. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23540

Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23538](#phase-23538) · [Earlier phase 20540](../../question_series/browse/water_sphere.md#phase-20540) (mixed) · Follow [23542](#phase-23542)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.24561403508772 | 171 | Clue absent 80/240, present 99/171; direction +1. |
| Evaluation rate difference | pass | 0.2431577467429 | 188 | Clue absent 74/227, present 107/188; direction +1. |
| Matched evaluation difference | pass | 0.23345943359241 | 415 | Matched 415/415 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.23783859780673 | 188 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 80/240, present 99/171; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.23783859780673. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23542. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23541

Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23539](#phase-23539) · [Earlier phase 20541](../../question_series/browse/water_erasure.md#phase-20541) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00096485876209615 | 17 | Ordinary brier. N=154, baseline 0.2463192521, candidate 0.2472841109. |
| Ordinary midpoint, log loss | fail | -0.001900641337326 | 17 | Ordinary log. N=154, baseline 0.6857804261, candidate 0.6876810674. |
| Sphere midpoint, Brier loss | fail | -0.00095604076391487 | 17 | Sphere brier. N=154, baseline 0.2463628952, candidate 0.2473189359. |
| Sphere midpoint, log loss | fail | -0.0018802689759349 | 17 | Sphere log. N=154, baseline 0.6858738438, candidate 0.6877541128. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=154, baseline 0.2463192521, candidate 0.2472841109. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=154, baseline 0.6858738438, candidate 0.6877541128. Score -0.0018802689759349. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23542

Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23540](#phase-23540) · [Earlier phase 20542](../../question_series/browse/water_overlap.md#phase-20542) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00074400751184447 | 69 | Ordinary brier. N=415, baseline 0.2349117408, candidate 0.2356557483. |
| Ordinary midpoint, log loss | fail | -0.0015106810496072 | 69 | Ordinary log. N=415, baseline 0.6625687578, candidate 0.6640794389. |
| Sphere midpoint, Brier loss | fail | -0.00073775511582352 | 69 | Sphere brier. N=415, baseline 0.2348670213, candidate 0.2356047765. |
| Sphere midpoint, log loss | fail | -0.0014968201405863 | 69 | Sphere log. N=415, baseline 0.6624747435, candidate 0.6639715636. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=415, baseline 0.2349117408, candidate 0.2356557483. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=415, baseline 0.6624747435, candidate 0.6639715636. Score -0.0014968201405863. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23543

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20543](../../question_series/browse/water_enrichment.md#phase-20543) · [Earlier phase 20543](../../question_series/browse/water_enrichment.md#phase-20543) (four_pass) · Follow [23544](#phase-23544) / [23545](#phase-23545)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.014142111721985 | 54 | Cross-fitted calibration. N=556, baseline 0.2451543144, candidate 0.2310122027. |
| Evaluation Brier loss | pass | 0.0096906553202314 | 78 | Evaluation. N=569, baseline 0.2368448981, candidate 0.2271542428. |
| Evaluation squared angular loss | pass | 0.026778946104718 | 78 | Evaluation angular loss. N=569, baseline 0.5918337653, candidate 0.5650548192. |
| Weakest evaluation block, Brier loss | pass | 0.00045576073433401 | 78 | Four block gains 0.0232034, 0.01144268, 0.0004557607, 0.00583053. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2451543144, candidate 0.2310122027. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0232034, 0.01144268, 0.0004557607, 0.00583053. Score 0.00045576073433401. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23544 and 23545. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23544

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23543](#phase-23543) · [Earlier phase 20544](../../question_series/browse/water_compression.md#phase-20544) (mixed) · Follow [23546](#phase-23546)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.42319674095375 | 78 | Clue absent 48/107, present 68/78; direction +1. |
| Evaluation rate difference | pass | 0.31264818059994 | 89 | Clue absent 59/109, present 76/89; direction +1. |
| Matched evaluation difference | pass | 0.33901193722622 | 198 | Matched 198/198 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.30141222554376 | 89 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 48/107, present 68/78; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.30141222554376. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23546. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23545

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23543](#phase-23543) · [Earlier phase 20545](../../question_series/browse/water_sphere.md#phase-20545) (mixed) · Follow [23547](#phase-23547)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.039795304033715 | 151 | Clue absent 118/220, present 87/151; direction +1. |
| Evaluation rate difference | pass | 0.16394357919483 | 166 | Clue absent 101/205, present 109/166; direction +1. |
| Matched evaluation difference | pass | 0.16318191848312 | 371 | Matched 371/371 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.15791948280929 | 166 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Failed — Calibration rate difference. Calibration rate difference. Clue absent 118/220, present 87/151; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.15791948280929. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23547. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 23546

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23544](#phase-23544) · [Earlier phase 20546](../../question_series/browse/water_erasure.md#phase-20546) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0051981459505094 | 13 | Ordinary brier. N=198, baseline 0.1979283876, candidate 0.1927302416. |
| Ordinary midpoint, log loss | pass | 0.012921539086202 | 13 | Ordinary log. N=198, baseline 0.5819866834, candidate 0.5690651443. |
| Sphere midpoint, Brier loss | pass | 0.0059484378949697 | 13 | Sphere brier. N=198, baseline 0.1969782487, candidate 0.1910298108. |
| Sphere midpoint, log loss | pass | 0.01550852826025 | 13 | Sphere log. N=198, baseline 0.5794419284, candidate 0.5639334001. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=198, baseline 0.1979283876, candidate 0.1927302416. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=198, baseline 0.5794419284, candidate 0.5639334001. Score 0.01550852826025. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23547

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23545](#phase-23545) · [Earlier phase 20547](../../question_series/browse/water_overlap.md#phase-20547) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00069692328628063 | 151 | Ordinary brier. N=371, baseline 0.2443023023, candidate 0.2449992256. |
| Ordinary midpoint, log loss | fail | -0.0014110769829884 | 151 | Ordinary log. N=371, baseline 0.6816935321, candidate 0.6831046091. |
| Sphere midpoint, Brier loss | fail | -0.00069745456469048 | 151 | Sphere brier. N=371, baseline 0.2443011805, candidate 0.2449986351. |
| Sphere midpoint, log loss | fail | -0.0014121613625303 | 151 | Sphere log. N=371, baseline 0.6816912452, candidate 0.6831034066. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=371, baseline 0.2443023023, candidate 0.2449992256. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=371, baseline 0.6816912452, candidate 0.6831034066. Score -0.0014121613625303. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23548

Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20548](../../question_series/browse/water_enrichment.md#phase-20548) · [Earlier phase 20548](../../question_series/browse/water_enrichment.md#phase-20548) (four_pass) · Follow [23549](#phase-23549) / [23550](#phase-23550)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.014012230910449 | 54 | Cross-fitted calibration. N=556, baseline 0.246986853, candidate 0.2329746221. |
| Evaluation Brier loss | pass | 0.012322355770622 | 78 | Evaluation. N=569, baseline 0.2468844589, candidate 0.2345621031. |
| Evaluation squared angular loss | pass | 0.027651834544389 | 78 | Evaluation angular loss. N=569, baseline 0.6094932222, candidate 0.5818413877. |
| Weakest evaluation block, Brier loss | pass | 0.0013528454808623 | 78 | Four block gains 0.001352845, 0.0239867, 0.006104639, 0.01224817. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.246986853, candidate 0.2329746221. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.001352845, 0.0239867, 0.006104639, 0.01224817. Score 0.0013528454808623. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23549 and 23550. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23549

Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23548](#phase-23548) · [Earlier phase 20549](../../question_series/browse/water_compression.md#phase-20549) (incomplete) · Follow [23551](#phase-23551)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23088904864606 | 78 | Clue absent 48/107, present 53/78; direction +1. |
| Evaluation rate difference | pass | 0.29594887125039 | 89 | Clue absent 40/109, present 59/89; direction +1. |
| Matched evaluation difference | pass | 0.30459477780906 | 198 | Matched 198/198 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.28471291619421 | 89 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 48/107, present 53/78; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.28471291619421. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23551. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23550

Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23548](#phase-23548) · [Earlier phase 20550](../../question_series/browse/water_sphere.md#phase-20550) (mixed) · Follow [23552](#phase-23552)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.25343166767008 | 151 | Clue absent 71/220, present 87/151; direction +1. |
| Evaluation rate difference | pass | 0.19353511607405 | 166 | Clue absent 69/205, present 88/166; direction +1. |
| Matched evaluation difference | pass | 0.19019976007928 | 371 | Matched 371/371 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.18751101968851 | 166 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 71/220, present 87/151; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.18751101968851. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23552. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23551

Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23549](#phase-23549) · [Earlier phase 20551](../../question_series/browse/water_erasure.md#phase-20551) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0097023045743079 | 13 | Ordinary brier. N=198, baseline 0.2388803862, candidate 0.2291780816. |
| Ordinary midpoint, log loss | pass | 0.019935624456139 | 13 | Ordinary log. N=198, baseline 0.670637461, candidate 0.6507018365. |
| Sphere midpoint, Brier loss | pass | 0.010022137066778 | 13 | Sphere brier. N=198, baseline 0.238831473, candidate 0.2288093359. |
| Sphere midpoint, log loss | pass | 0.020615261079522 | 13 | Sphere log. N=198, baseline 0.6705346558, candidate 0.6499193947. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=198, baseline 0.2388803862, candidate 0.2291780816. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=198, baseline 0.6705346558, candidate 0.6499193947. Score 0.020615261079522. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23552

Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23550](#phase-23550) · [Earlier phase 20552](../../question_series/browse/water_overlap.md#phase-20552) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0044009514227024 | 61 | Ordinary brier. N=371, baseline 0.2360282445, candidate 0.2316272931. |
| Ordinary midpoint, log loss | pass | 0.0094629303086073 | 61 | Ordinary log. N=371, baseline 0.6647882391, candidate 0.6553253088. |
| Sphere midpoint, Brier loss | pass | 0.0045545452079118 | 61 | Sphere brier. N=371, baseline 0.2359983279, candidate 0.2314437827. |
| Sphere midpoint, log loss | pass | 0.009817171548257 | 61 | Sphere log. N=371, baseline 0.6647244142, candidate 0.6549072426. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=371, baseline 0.2360282445, candidate 0.2316272931. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=371, baseline 0.6647244142, candidate 0.6549072426. Score 0.009817171548257. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23553

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20553](../../question_series/browse/water_enrichment.md#phase-20553) · [Earlier phase 20553](../../question_series/browse/water_enrichment.md#phase-20553) (mixed) · Follow [23554](#phase-23554) / [23555](#phase-23555)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0055819760397363 | 32 | Cross-fitted calibration. N=556, baseline 0.247867677, candidate 0.2422857009. |
| Evaluation Brier loss | pass | 0.010878120702026 | 51 | Evaluation. N=569, baseline 0.2412496755, candidate 0.2303715548. |
| Evaluation squared angular loss | pass | 0.021704479302207 | 51 | Evaluation angular loss. N=569, baseline 0.599555875, candidate 0.5778513957. |
| Weakest evaluation block, Brier loss | pass | 0.0005084392677443 | 51 | Four block gains 0.02273281, 0.0005084393, 0.01400609, 0.01123537. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.247867677, candidate 0.2422857009. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02273281, 0.0005084393, 0.01400609, 0.01123537. Score 0.0005084392677443. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23554 and 23555. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23554

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23553](#phase-23553) · [Earlier phase 20554](../../question_series/browse/water_compression.md#phase-20554) (mixed) · Follow [23556](#phase-23556)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1078431372549 | 51 | Clue absent 42/84, present 31/51; direction +1. |
| Evaluation rate difference | pass | 0.22199367088608 | 79 | Clue absent 43/80, present 60/79; direction +1. |
| Matched evaluation difference | pass | 0.21928161928162 | 159 | Matched 159/159 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.20933544303797 | 79 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 42/84, present 31/51; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.20933544303797. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23556. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23555

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23553](#phase-23553) · [Earlier phase 20555](../../question_series/browse/water_sphere.md#phase-20555) (mixed) · Follow [23557](#phase-23557)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.18634114763952 | 178 | Clue absent 124/243, present 124/178; direction +1. |
| Evaluation rate difference | pass | 0.21022727272727 | 176 | Clue absent 117/234, present 125/176; direction +1. |
| Matched evaluation difference | pass | 0.21260049474335 | 410 | Matched 410/410 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.20454545454545 | 176 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 124/243, present 124/178; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.20454545454545. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23557. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23556

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23554](#phase-23554) · [Earlier phase 20556](../../question_series/browse/water_erasure.md#phase-20556) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.021928156653464 | 23 | Ordinary brier. N=159, baseline 0.2332470326, candidate 0.211318876. |
| Ordinary midpoint, log loss | pass | 0.046446975519567 | 23 | Ordinary log. N=159, baseline 0.6594261796, candidate 0.6129792041. |
| Sphere midpoint, Brier loss | pass | 0.023023289768913 | 23 | Sphere brier. N=159, baseline 0.233217133, candidate 0.2101938432. |
| Sphere midpoint, log loss | pass | 0.048973052903444 | 23 | Sphere log. N=159, baseline 0.6593650827, candidate 0.6103920298. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=159, baseline 0.2332470326, candidate 0.211318876. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=159, baseline 0.6593650827, candidate 0.6103920298. Score 0.048973052903444. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23557

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23555](#phase-23555) · [Earlier phase 20557](../../question_series/browse/water_overlap.md#phase-20557) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.015387554135189 | 80 | Ordinary brier. N=410, baseline 0.2344164969, candidate 0.2190289428. |
| Ordinary midpoint, log loss | pass | 0.034344903554539 | 80 | Ordinary log. N=410, baseline 0.6612812225, candidate 0.6269363189. |
| Sphere midpoint, Brier loss | pass | 0.016473543953765 | 80 | Sphere brier. N=410, baseline 0.2343736931, candidate 0.2179001491. |
| Sphere midpoint, log loss | pass | 0.037265433771121 | 80 | Sphere log. N=410, baseline 0.6611866457, candidate 0.6239212119. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=410, baseline 0.2344164969, candidate 0.2190289428. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=410, baseline 0.6611866457, candidate 0.6239212119. Score 0.037265433771121. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23558

Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20558](../../question_series/browse/water_enrichment.md#phase-20558) · [Earlier phase 20558](../../question_series/browse/water_enrichment.md#phase-20558) (mixed) · Follow [23559](#phase-23559) / [23560](#phase-23560)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.01337981271702 | 32 | Cross-fitted calibration. N=556, baseline 0.2493759546, candidate 0.2359961419. |
| Evaluation Brier loss | pass | 0.011553109754395 | 51 | Evaluation. N=569, baseline 0.2476796848, candidate 0.2361265751. |
| Evaluation squared angular loss | pass | 0.027090025731632 | 51 | Evaluation angular loss. N=569, baseline 0.6125199544, candidate 0.5854299287. |
| Weakest evaluation block, Brier loss | pass | 0.0022556522064421 | 51 | Four block gains 0.002255652, 0.02180177, 0.005576101, 0.01161783. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2493759546, candidate 0.2359961419. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.002255652, 0.02180177, 0.005576101, 0.01161783. Score 0.0022556522064421. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23559 and 23560. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23559

Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23558](#phase-23558) · [Earlier phase 20559](../../question_series/browse/water_compression.md#phase-20559) (mixed) · Follow [23561](#phase-23561)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.29761904761905 | 51 | Clue absent 31/84, present 34/51; direction +1. |
| Evaluation rate difference | pass | 0.18196202531646 | 79 | Clue absent 30/80, present 44/79; direction +1. |
| Matched evaluation difference | pass | 0.2045168730883 | 159 | Matched 159/159 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.16930379746835 | 79 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 31/84, present 34/51; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.16930379746835. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23561. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23560

Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23558](#phase-23558) · [Earlier phase 20560](../../question_series/browse/water_sphere.md#phase-20560) (mixed) · Follow [23562](#phase-23562)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23336570028205 | 178 | Clue absent 88/243, present 106/178; direction +1. |
| Evaluation rate difference | pass | 0.24762043512044 | 176 | Clue absent 79/234, present 103/176; direction +1. |
| Matched evaluation difference | pass | 0.24836706213586 | 410 | Matched 410/410 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.24193861693862 | 176 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 88/243, present 106/178; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.24193861693862. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23562. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23561

Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23559](#phase-23559) · [Earlier phase 20561](../../question_series/browse/water_erasure.md#phase-20561) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0012235351641792 | 25 | Ordinary brier. N=159, baseline 0.2419607668, candidate 0.2407372316. |
| Ordinary midpoint, log loss | pass | 0.0025094843612037 | 25 | Ordinary log. N=159, baseline 0.6769899172, candidate 0.6744804328. |
| Sphere midpoint, Brier loss | pass | 0.001282318786227 | 25 | Sphere brier. N=159, baseline 0.2419569566, candidate 0.2406746378. |
| Sphere midpoint, log loss | pass | 0.0026323413328433 | 25 | Sphere log. N=159, baseline 0.6769821016, candidate 0.6743497603. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=159, baseline 0.2419607668, candidate 0.2407372316. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=159, baseline 0.6769821016, candidate 0.6743497603. Score 0.0026323413328433. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23562

Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23560](#phase-23560) · [Earlier phase 20562](../../question_series/browse/water_overlap.md#phase-20562) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0067289702890276 | 80 | Ordinary brier. N=410, baseline 0.2363817177, candidate 0.2296527474. |
| Ordinary midpoint, log loss | pass | 0.014064237276402 | 80 | Ordinary log. N=410, baseline 0.6657028699, candidate 0.6516386326. |
| Sphere midpoint, Brier loss | pass | 0.007002602715782 | 80 | Sphere brier. N=410, baseline 0.2363318374, candidate 0.2293292347. |
| Sphere midpoint, log loss | pass | 0.014666508618798 | 80 | Sphere log. N=410, baseline 0.6656006188, candidate 0.6509341102. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=410, baseline 0.2363817177, candidate 0.2296527474. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=410, baseline 0.6656006188, candidate 0.6509341102. Score 0.014666508618798. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23563

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20563](../../question_series/browse/water_enrichment.md#phase-20563) · [Earlier phase 20563](../../question_series/browse/water_enrichment.md#phase-20563) (four_pass) · Follow [23564](#phase-23564) / [23565](#phase-23565)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0058429524840069 | 31 | Cross-fitted calibration. N=556, baseline 0.2465540123, candidate 0.2407110598. |
| Evaluation Brier loss | pass | 0.0094776564420438 | 55 | Evaluation. N=569, baseline 0.2391711137, candidate 0.2296934573. |
| Evaluation squared angular loss | pass | 0.021024046193808 | 55 | Evaluation angular loss. N=569, baseline 0.5963217932, candidate 0.575297747. |
| Weakest evaluation block, Brier loss | fail | -0.00065781387258346 | 55 | Four block gains 0.02448286, -0.0006578139, 0.009088841, 0.009999759. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2465540123, candidate 0.2407110598. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.02448286, -0.0006578139, 0.009088841, 0.009999759. Score -0.00065781387258346. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23564 and 23565. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23564

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23563](#phase-23563) · [Earlier phase 20564](../../question_series/browse/water_compression.md#phase-20564) (mixed) · Follow [23566](#phase-23566)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.31436100131752 | 55 | Clue absent 31/69, present 42/55; direction +1. |
| Evaluation rate difference | pass | 0.21498493975904 | 64 | Clue absent 47/83, present 50/64; direction +1. |
| Matched evaluation difference | pass | 0.22695114220538 | 147 | Matched 147/147 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.19935993975904 | 64 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 31/69, present 42/55; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.19935993975904. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23566. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23565

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23563](#phase-23563) · [Earlier phase 20565](../../question_series/browse/water_sphere.md#phase-20565) (mixed) · Follow [23567](#phase-23567)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12616947340283 | 174 | Clue absent 135/258, present 113/174; direction +1. |
| Evaluation rate difference | pass | 0.21762879354502 | 191 | Clue absent 113/231, present 135/191; direction +1. |
| Matched evaluation difference | pass | 0.21683319899403 | 422 | Matched 422/422 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21239319145078 | 191 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 135/258, present 113/174; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21239319145078. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23567. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23566

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23564](#phase-23564) · [Earlier phase 20566](../../question_series/browse/water_erasure.md#phase-20566) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0079429357420255 | 14 | Ordinary brier. N=147, baseline 0.2194013582, candidate 0.2114584224. |
| Ordinary midpoint, log loss | pass | 0.019001912420463 | 14 | Ordinary log. N=147, baseline 0.6299865501, candidate 0.6109846376. |
| Sphere midpoint, Brier loss | pass | 0.0089737206647569 | 14 | Sphere brier. N=147, baseline 0.2191167569, candidate 0.2101430362. |
| Sphere midpoint, log loss | pass | 0.021859314128377 | 14 | Sphere log. N=147, baseline 0.6293406463, candidate 0.6074813322. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=147, baseline 0.2194013582, candidate 0.2114584224. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=147, baseline 0.6293406463, candidate 0.6074813322. Score 0.021859314128377. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23567

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23565](#phase-23565) · [Earlier phase 20567](../../question_series/browse/water_overlap.md#phase-20567) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.019475854194437 | 85 | Ordinary brier. N=422, baseline 0.2366408911, candidate 0.2171650369. |
| Ordinary midpoint, log loss | pass | 0.04224770367771 | 85 | Ordinary log. N=422, baseline 0.6660232369, candidate 0.6237755333. |
| Sphere midpoint, Brier loss | pass | 0.020585874782617 | 85 | Sphere brier. N=422, baseline 0.2366166913, candidate 0.2160308165. |
| Sphere midpoint, log loss | pass | 0.045053202976748 | 85 | Sphere log. N=422, baseline 0.6659719583, candidate 0.6209187553. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=422, baseline 0.2366408911, candidate 0.2171650369. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=422, baseline 0.6659719583, candidate 0.6209187553. Score 0.045053202976748. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23568

Water exchange around an ion pair · retention of at least one original water · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20568](../../question_series/browse/water_enrichment.md#phase-20568) · [Earlier phase 20568](../../question_series/browse/water_enrichment.md#phase-20568) (mixed) · Follow [23569](#phase-23569) / [23570](#phase-23570)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.015307123411445 | 31 | Cross-fitted calibration. N=556, baseline 0.2502513175, candidate 0.2349441941. |
| Evaluation Brier loss | pass | 0.013631490306026 | 55 | Evaluation. N=569, baseline 0.2507758022, candidate 0.2371443119. |
| Evaluation squared angular loss | pass | 0.029535495100313 | 55 | Evaluation angular loss. N=569, baseline 0.6167243885, candidate 0.5871888934. |
| Weakest evaluation block, Brier loss | pass | 0.0045858417875302 | 55 | Four block gains 0.004585842, 0.0233122, 0.007373764, 0.01425936. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2502513175, candidate 0.2349441941. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.004585842, 0.0233122, 0.007373764, 0.01425936. Score 0.0045858417875302. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23569 and 23570. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23569

Water exchange around an ion pair · retention of at least one original water · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23568](#phase-23568) · [Earlier phase 20569](../../question_series/browse/water_compression.md#phase-20569) (mixed) · Follow [23571](#phase-23571)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.28511198945982 | 55 | Clue absent 28/69, present 38/55; direction +1. |
| Evaluation rate difference | pass | 0.31664156626506 | 64 | Clue absent 23/83, present 38/64; direction +1. |
| Matched evaluation difference | pass | 0.32943266841572 | 147 | Matched 147/147 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.30101656626506 | 64 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 28/69, present 38/55; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.30101656626506. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23571. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23570

Water exchange around an ion pair · retention of at least one original water · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23568](#phase-23568) · [Earlier phase 20570](../../question_series/browse/water_sphere.md#phase-20570) (mixed) · Follow [23572](#phase-23572)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23349371825715 | 174 | Clue absent 91/258, present 102/174; direction +1. |
| Evaluation rate difference | pass | 0.19838625597788 | 191 | Clue absent 86/231, present 109/191; direction +1. |
| Matched evaluation difference | pass | 0.2018343971554 | 422 | Matched 422/422 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.19315065388364 | 191 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 91/258, present 102/174; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.19315065388364. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23572. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23571

Water exchange around an ion pair · retention of at least one original water · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23569](#phase-23569) · [Earlier phase 20571](../../question_series/browse/water_erasure.md#phase-20571) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.004756980995776 | 14 | Ordinary brier. N=147, baseline 0.239148819, candidate 0.234391838. |
| Ordinary midpoint, log loss | pass | 0.0099188303786397 | 14 | Ordinary log. N=147, baseline 0.6713925033, candidate 0.6614736729. |
| Sphere midpoint, Brier loss | pass | 0.0051213660540514 | 14 | Sphere brier. N=147, baseline 0.2391172017, candidate 0.2339958356. |
| Sphere midpoint, log loss | pass | 0.01069239412089 | 14 | Sphere log. N=147, baseline 0.6713310022, candidate 0.6606386081. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=147, baseline 0.239148819, candidate 0.234391838. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=147, baseline 0.6713310022, candidate 0.6606386081. Score 0.01069239412089. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23572

Water exchange around an ion pair · retention of at least one original water · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23570](#phase-23570) · [Earlier phase 20572](../../question_series/browse/water_overlap.md#phase-20572) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0072684008541294 | 85 | Ordinary brier. N=422, baseline 0.2405728311, candidate 0.2333044302. |
| Ordinary midpoint, log loss | pass | 0.01515071814522 | 85 | Ordinary log. N=422, baseline 0.6741353766, candidate 0.6589846584. |
| Sphere midpoint, Brier loss | pass | 0.0074816292064728 | 85 | Sphere brier. N=422, baseline 0.2405511335, candidate 0.2330695043. |
| Sphere midpoint, log loss | pass | 0.015621810332817 | 85 | Sphere log. N=422, baseline 0.6740908064, candidate 0.6584689961. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=422, baseline 0.2405728311, candidate 0.2333044302. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [at least two current cone waters]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=422, baseline 0.6740908064, candidate 0.6584689961. Score 0.015621810332817. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
