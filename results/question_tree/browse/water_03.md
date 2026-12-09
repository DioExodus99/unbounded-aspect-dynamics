# Water exchange around an ion pair · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 23573

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20573](../../question_series/browse/water_enrichment.md#phase-20573) · [Earlier phase 20573](../../question_series/browse/water_enrichment.md#phase-20573) (mixed) · Follow [23574](#phase-23574) / [23575](#phase-23575)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0010753623713703 | 30 | Cross-fitted calibration. N=556, baseline 0.2462810727, candidate 0.2452057103. |
| Evaluation Brier loss | fail | -0.0001172466294756 | 51 | Evaluation. N=569, baseline 0.2412747045, candidate 0.2413919511. |
| Evaluation squared angular loss | pass | 0.00041874339924486 | 51 | Evaluation angular loss. N=569, baseline 0.5991164168, candidate 0.5986976734. |
| Weakest evaluation block, Brier loss | fail | -0.0020722009125902 | 51 | Four block gains 0.002388711, -0.002072201, 0.002676996, -0.001674045. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2462810727, candidate 0.2452057103. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [six or more waters in the full shell]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.002388711, -0.002072201, 0.002676996, -0.001674045. Score -0.0020722009125902. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23574 and 23575. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 23574

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23573](#phase-23573) · [Earlier phase 20574](../../question_series/browse/water_compression.md#phase-20574) (four_fail) · Follow [23576](#phase-23576)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0016826923076923 | 104 | Clue absent 58/104, present 179/320; direction +1. |
| Evaluation rate difference | fail | 0.087975665036383 | 101 | Clue absent 55/101, present 210/332; direction +1. |
| Matched evaluation difference | fail | 0.095665572117331 | 433 | Matched 433/433 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.078074674937373 | 101 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 58/104, present 179/320; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [six or more waters in the full shell], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.078074674937373. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23576. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23575

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23573](#phase-23573) · [Earlier phase 20575](../../question_series/browse/water_sphere.md#phase-20575) (mixed) · Follow [23577](#phase-23577)

**Conclusion** · Supported — Calibration rate difference, Matched evaluation difference. Failed — Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.17429193899782 | 51 | Clue absent 27/51, present 57/81; direction +1. |
| Evaluation rate difference | fail | 0.068421052631579 | 60 | Clue absent 33/60, present 47/76; direction +1. |
| Matched evaluation difference | pass | 0.12150747238467 | 83 | Matched 83/136 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.051754385964912 | 60 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Matched evaluation difference. Failed — Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 27/51, present 57/81; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [six or more waters in the full shell], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.051754385964912. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23577. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 23576

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23574](#phase-23574) · [Earlier phase 20576](../../question_series/browse/water_erasure.md#phase-20576) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0029355647940691 | 104 | Ordinary brier. N=433, baseline 0.2402565343, candidate 0.2373209695. |
| Ordinary midpoint, log loss | pass | 0.005992441660654 | 104 | Ordinary log. N=433, baseline 0.6735852431, candidate 0.6675928014. |
| Sphere midpoint, Brier loss | pass | 0.0029471621667057 | 104 | Sphere brier. N=433, baseline 0.2402565344, candidate 0.2373093722. |
| Sphere midpoint, log loss | pass | 0.0060162937283812 | 104 | Sphere log. N=433, baseline 0.6735852432, candidate 0.6675689495. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=433, baseline 0.2402565343, candidate 0.2373209695. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [positive mean water projection toward the chloride]. Third clue [six or more waters in the full shell]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=433, baseline 0.6735852432, candidate 0.6675689495. Score 0.0060162937283812. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23577

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23575](#phase-23575) · [Earlier phase 20577](../../question_series/browse/water_overlap.md#phase-20577) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 136 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 136 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 136 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 136 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 136 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [shell angular spread above the calibration median]. Third clue [six or more waters in the full shell]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 136 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23578

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20578](../../question_series/browse/water_enrichment.md#phase-20578) · [Earlier phase 20578](../../question_series/browse/water_enrichment.md#phase-20578) (four_pass) · Follow [23579](#phase-23579) / [23580](#phase-23580)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00074754031001809 | 17 | Cross-fitted calibration. N=556, baseline 0.2308098475, candidate 0.2300623072. |
| Evaluation Brier loss | fail | -0.0018062248393916 | 27 | Evaluation. N=569, baseline 0.2357977835, candidate 0.2376040083. |
| Evaluation squared angular loss | fail | -0.0025771942696016 | 27 | Evaluation angular loss. N=569, baseline 0.5823522617, candidate 0.5849294559. |
| Weakest evaluation block, Brier loss | fail | -0.0048096987835999 | 27 | Four block gains -0.001335347, -0.004809699, 0.003760559, -0.002959121. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2308098475, candidate 0.2300623072. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [positive mean water projection toward the chloride]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001335347, -0.004809699, 0.003760559, -0.002959121. Score -0.0048096987835999. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23579 and 23580. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23579

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23578](#phase-23578) · [Earlier phase 20579](../../question_series/browse/water_compression.md#phase-20579) (four_fail) · Follow [23581](#phase-23581)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.070170733887548 | 198 | Clue absent 100/198, present 130/226; direction +1. |
| Evaluation rate difference | fail | -0.031867472461532 | 202 | Clue absent 107/202, present 115/231; direction +1. |
| Matched evaluation difference | fail | -0.034191003910351 | 433 | Matched 433/433 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.036817967511037 | 202 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 100/198, present 130/226; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [positive mean water projection toward the chloride], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.036817967511037. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23581. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23580

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23578](#phase-23578) · [Earlier phase 20580](../../question_series/browse/water_sphere.md#phase-20580) (four_pass) · Follow [23582](#phase-23582)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0031746031746032 | 27 | Clue absent 23/105, present 6/27; direction +1. |
| Evaluation rate difference | fail | -0.070833333333333 | 40 | Clue absent 26/96, present 8/40; direction +1. |
| Matched evaluation difference | fail | -0.083062920459042 | 132 | Matched 132/136 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.095833333333333 | 40 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 23/105, present 6/27; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [positive mean water projection toward the chloride], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.095833333333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23582. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23581

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23579](#phase-23579) · [Earlier phase 20581](../../question_series/browse/water_erasure.md#phase-20581) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00079778368682565 | 198 | Ordinary brier. N=433, baseline 0.251573981, candidate 0.2507761973. |
| Ordinary midpoint, log loss | pass | 0.0016132198335835 | 198 | Ordinary log. N=433, baseline 0.6963214321, candidate 0.6947082122. |
| Sphere midpoint, Brier loss | pass | 0.00079972607246953 | 198 | Sphere brier. N=433, baseline 0.2515759309, candidate 0.2507762049. |
| Sphere midpoint, log loss | pass | 0.0016171610446489 | 198 | Sphere log. N=433, baseline 0.6963253886, candidate 0.6947082275. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=433, baseline 0.251573981, candidate 0.2507761973. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [shell angular spread above the calibration median]. Third clue [positive mean water projection toward the chloride]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=433, baseline 0.6963253886, candidate 0.6947082275. Score 0.0016171610446489. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23582

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23580](#phase-23580) · [Earlier phase 20582](../../question_series/browse/water_overlap.md#phase-20582) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0013130157084389 | 27 | Ordinary brier. N=136, baseline 0.1883728296, candidate 0.1870598138. |
| Ordinary midpoint, log loss | pass | 0.0037538601125993 | 27 | Ordinary log. N=136, baseline 0.5647965273, candidate 0.5610426672. |
| Sphere midpoint, Brier loss | pass | 0.0013050524695754 | 27 | Sphere brier. N=136, baseline 0.1883724999, candidate 0.1870674474. |
| Sphere midpoint, log loss | pass | 0.0037317616619342 | 27 | Sphere log. N=136, baseline 0.5647955879, candidate 0.5610638263. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=136, baseline 0.1883728296, candidate 0.1870598138. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [shell angular spread above the calibration median]. Third clue [positive mean water projection toward the chloride]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=136, baseline 0.5647955879, candidate 0.5610638263. Score 0.0037317616619342. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23583

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20583](../../question_series/browse/water_enrichment.md#phase-20583) · [Earlier phase 20583](../../question_series/browse/water_enrichment.md#phase-20583) (four_pass) · Follow [23584](#phase-23584) / [23585](#phase-23585)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0011092974906202 | 24 | Cross-fitted calibration. N=556, baseline 0.245083281, candidate 0.2439739835. |
| Evaluation Brier loss | pass | 0.0028747036398736 | 36 | Evaluation. N=569, baseline 0.2381217192, candidate 0.2352470156. |
| Evaluation squared angular loss | pass | 0.0054724457156615 | 36 | Evaluation angular loss. N=569, baseline 0.5938324695, candidate 0.5883600238. |
| Weakest evaluation block, Brier loss | pass | 0.0010737774138452 | 36 | Four block gains 0.002950062, 0.00436006, 0.003421548, 0.001073777. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.245083281, candidate 0.2439739835. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.002950062, 0.00436006, 0.003421548, 0.001073777. Score 0.0010737774138452. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23584 and 23585. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23584

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23583](#phase-23583) · [Earlier phase 20584](../../question_series/browse/water_compression.md#phase-20584) (four_fail) · Follow [23586](#phase-23586)

**Conclusion** · Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference, Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.075648360030511 | 184 | Clue absent 101/184, present 178/285; direction +1. |
| Evaluation rate difference | pass | 0.12703932035185 | 188 | Clue absent 103/188, present 191/283; direction +1. |
| Matched evaluation difference | fail | 0.090972459557986 | 471 | Matched 471/471 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.12172017141568 | 188 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Worst single label flip. Failed — Calibration rate difference, Matched evaluation difference. Calibration rate difference. Clue absent 101/184, present 178/285; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.12172017141568. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23586. |

Ordinary decision code 10. Equivalent UAD sphere point (0.24242424242424, 0.24242424242424, -0.93939393939394).

## Phase 23585

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23583](#phase-23583) · [Earlier phase 20585](../../question_series/browse/water_sphere.md#phase-20585) (mixed) · Follow [23587](#phase-23587)

**Conclusion** · Supported — Calibration rate difference, Matched evaluation difference. Failed — Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11274509803922 | 36 | Clue absent 27/51, present 15/36; direction -1. |
| Evaluation rate difference | fail | 0.076315789473684 | 38 | Clue absent 33/60, present 18/38; direction -1. |
| Matched evaluation difference | pass | 0.11658692185008 | 90 | Matched 90/98 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.05 | 38 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Matched evaluation difference. Failed — Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 27/51, present 15/36; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23587. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 23586

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23584](#phase-23584) · [Earlier phase 20586](../../question_series/browse/water_erasure.md#phase-20586) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00040529681810905 | 184 | Ordinary brier. N=471, baseline 0.2335072037, candidate 0.2331019069. |
| Ordinary midpoint, log loss | pass | 0.00086462888161432 | 184 | Ordinary log. N=471, baseline 0.6597662202, candidate 0.6589015914. |
| Sphere midpoint, Brier loss | pass | 0.00041112027106399 | 184 | Sphere brier. N=471, baseline 0.2335047583, candidate 0.2330936381. |
| Sphere midpoint, log loss | pass | 0.00087696628728529 | 184 | Sphere log. N=471, baseline 0.6597609969, candidate 0.6588840306. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=471, baseline 0.2335072037, candidate 0.2331019069. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=471, baseline 0.6597609969, candidate 0.6588840306. Score 0.00087696628728529. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23587

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23585](#phase-23585) · [Earlier phase 20587](../../question_series/browse/water_overlap.md#phase-20587) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 98 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 98 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 98 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 98 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 98 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [shell angular spread above the calibration median]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 98 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23588

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20588](../../question_series/browse/water_enrichment.md#phase-20588) · [Earlier phase 20588](../../question_series/browse/water_enrichment.md#phase-20588) (four_pass) · Follow [23589](#phase-23589) / [23590](#phase-23590)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0062403193673285 | 24 | Cross-fitted calibration. N=556, baseline 0.2458002392, candidate 0.2395599198. |
| Evaluation Brier loss | pass | 0.0053389729081104 | 36 | Evaluation. N=569, baseline 0.239305547, candidate 0.2339665741. |
| Evaluation squared angular loss | pass | 0.013604775536282 | 36 | Evaluation angular loss. N=569, baseline 0.5957711152, candidate 0.5821663396. |
| Weakest evaluation block, Brier loss | fail | -0.00056520509841729 | 36 | Four block gains 0.02023389, 0.001407713, 0.005972161, -0.0005652051. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2458002392, candidate 0.2395599198. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.02023389, 0.001407713, 0.005972161, -0.0005652051. Score -0.00056520509841729. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23589 and 23590. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23589

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23588](#phase-23588) · [Earlier phase 20589](../../question_series/browse/water_compression.md#phase-20589) (four_fail) · Follow [23591](#phase-23591)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16466437833715 | 184 | Clue absent 73/184, present 160/285; direction +1. |
| Evaluation rate difference | pass | 0.13812871212691 | 188 | Clue absent 77/188, present 155/283; direction +1. |
| Matched evaluation difference | pass | 0.14343671679198 | 471 | Matched 471/471 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13280956319074 | 188 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 73/184, present 160/285; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13280956319074. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23591. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23590

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23588](#phase-23588) · [Earlier phase 20590](../../question_series/browse/water_sphere.md#phase-20590) (four_pass) · Follow [23592](#phase-23592)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.2483660130719 | 36 | Clue absent 10/51, present 16/36; direction +1. |
| Evaluation rate difference | pass | 0.20175438596491 | 38 | Clue absent 10/60, present 14/38; direction +1. |
| Matched evaluation difference | pass | 0.21259968102073 | 90 | Matched 90/98 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.17543859649123 | 38 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 10/51, present 16/36; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.17543859649123. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23592. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23591

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23589](#phase-23589) · [Earlier phase 20591](../../question_series/browse/water_erasure.md#phase-20591) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00074416477125225 | 36 | Ordinary brier. N=471, baseline 0.2461398178, candidate 0.2468839825. |
| Ordinary midpoint, log loss | fail | -0.0014969893978205 | 36 | Ordinary log. N=471, baseline 0.6854086599, candidate 0.6869056493. |
| Sphere midpoint, Brier loss | fail | -0.00075114671206089 | 36 | Sphere brier. N=471, baseline 0.2461304955, candidate 0.2468816422. |
| Sphere midpoint, log loss | fail | -0.0015111263880819 | 36 | Sphere log. N=471, baseline 0.6853898245, candidate 0.6869009509. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=471, baseline 0.2461398178, candidate 0.2468839825. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=471, baseline 0.6853898245, candidate 0.6869009509. Score -0.0015111263880819. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23592

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23590](#phase-23590) · [Earlier phase 20592](../../question_series/browse/water_overlap.md#phase-20592) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 98 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 98 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 98 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 98 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 98 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [shell angular spread above the calibration median]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 98 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23593

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20593](../../question_series/browse/water_enrichment.md#phase-20593) · [Earlier phase 20593](../../question_series/browse/water_enrichment.md#phase-20593) (four_pass) · Follow [23594](#phase-23594) / [23595](#phase-23595)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0090033235780999 | 49 | Cross-fitted calibration. N=556, baseline 0.2461892141, candidate 0.2371858905. |
| Evaluation Brier loss | pass | 0.0087098942910217 | 79 | Evaluation. N=569, baseline 0.2381811166, candidate 0.2294712223. |
| Evaluation squared angular loss | pass | 0.019317457962597 | 79 | Evaluation angular loss. N=569, baseline 0.5946971296, candidate 0.5753796717. |
| Weakest evaluation block, Brier loss | pass | 0.00058005556403323 | 79 | Four block gains 0.001489814, 0.02572712, 0.003591189, 0.0005800556. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2461892141, candidate 0.2371858905. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.001489814, 0.02572712, 0.003591189, 0.0005800556. Score 0.00058005556403323. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23594 and 23595. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23594

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23593](#phase-23593) · [Earlier phase 20594](../../question_series/browse/water_compression.md#phase-20594) (four_fail) · Follow [23596](#phase-23596)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.19904640813732 | 130 | Clue absent 59/130, present 158/242; direction +1. |
| Evaluation rate difference | pass | 0.19099506578947 | 152 | Clue absent 82/152, present 187/256; direction +1. |
| Matched evaluation difference | pass | 0.18011517537489 | 408 | Matched 408/408 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.18441611842105 | 152 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 59/130, present 158/242; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.18441611842105. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23596. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23595

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23593](#phase-23593) · [Earlier phase 20595](../../question_series/browse/water_sphere.md#phase-20595) (four_fail) · Follow [23597](#phase-23597)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.21410488245931 | 79 | Clue absent 69/105, present 35/79; direction -1. |
| Evaluation rate difference | pass | 0.22403846153846 | 65 | Clue absent 54/96, present 22/65; direction -1. |
| Matched evaluation difference | pass | 0.23781676413255 | 157 | Matched 157/161 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.20865384615385 | 65 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 69/105, present 35/79; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.20865384615385. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23597. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23596

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23594](#phase-23594) · [Earlier phase 20596](../../question_series/browse/water_erasure.md#phase-20596) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00020287926683735 | 52 | Ordinary brier. N=408, baseline 0.2242344503, candidate 0.224031571. |
| Ordinary midpoint, log loss | pass | 0.00037919395423958 | 52 | Ordinary log. N=408, baseline 0.6408151325, candidate 0.6404359385. |
| Sphere midpoint, Brier loss | pass | 0.0002005805072948 | 52 | Sphere brier. N=408, baseline 0.2241897413, candidate 0.2239891608. |
| Sphere midpoint, log loss | pass | 0.00037453976701296 | 52 | Sphere log. N=408, baseline 0.6407207348, candidate 0.6403461951. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=408, baseline 0.2242344503, candidate 0.224031571. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=408, baseline 0.6407207348, candidate 0.6403461951. Score 0.00037453976701296. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23597

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23595](#phase-23595) · [Earlier phase 20597](../../question_series/browse/water_overlap.md#phase-20597) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00036078786764612 | 35 | Ordinary brier. N=161, baseline 0.2496003964, candidate 0.2499611842. |
| Ordinary midpoint, log loss | fail | -0.00074960104081723 | 35 | Ordinary log. N=161, baseline 0.6924379125, candidate 0.6931875135. |
| Sphere midpoint, Brier loss | fail | -0.00034189466003712 | 35 | Sphere brier. N=161, baseline 0.2496322141, candidate 0.2499741088. |
| Sphere midpoint, log loss | fail | -0.00071315752278667 | 35 | Sphere log. N=161, baseline 0.6925043771, candidate 0.6932175346. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=161, baseline 0.2496003964, candidate 0.2499611842. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [shell angular spread above the calibration median]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=161, baseline 0.6925043771, candidate 0.6932175346. Score -0.00071315752278667. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23598

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20598](../../question_series/browse/water_enrichment.md#phase-20598) · [Earlier phase 20598](../../question_series/browse/water_enrichment.md#phase-20598) (four_pass) · Follow [23599](#phase-23599) / [23600](#phase-23600)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0053354765719069 | 49 | Cross-fitted calibration. N=556, baseline 0.237460817, candidate 0.2321253404. |
| Evaluation Brier loss | pass | 0.0069611553945947 | 79 | Evaluation. N=569, baseline 0.2490209112, candidate 0.2420597559. |
| Evaluation squared angular loss | pass | 0.014686662005583 | 79 | Evaluation angular loss. N=569, baseline 0.6087610368, candidate 0.5940743748. |
| Weakest evaluation block, Brier loss | pass | 0.0024300712511264 | 79 | Four block gains 0.02079675, 0.004271892, 0.004741837, 0.002430071. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.237460817, candidate 0.2321253404. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02079675, 0.004271892, 0.004741837, 0.002430071. Score 0.0024300712511264. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23599 and 23600. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23599

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23598](#phase-23598) · [Earlier phase 20599](../../question_series/browse/water_compression.md#phase-20599) (four_fail) · Follow [23601](#phase-23601)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Failed — Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.12523839796567 | 130 | Clue absent 60/130, present 142/242; direction +1. |
| Evaluation rate difference | pass | 0.12602796052632 | 152 | Clue absent 61/152, present 135/256; direction +1. |
| Matched evaluation difference | fail | 0.095200455750851 | 408 | Matched 408/408 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.11944901315789 | 152 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Failed — Matched evaluation difference. Calibration rate difference. Clue absent 60/130, present 142/242; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.11944901315789. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23601. |

Ordinary decision code 37. Equivalent UAD sphere point (0.79012345679012, 0.19753086419753, -0.58024691358025).

## Phase 23600

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23598](#phase-23598) · [Earlier phase 20600](../../question_series/browse/water_sphere.md#phase-20600) (four_pass) · Follow [23602](#phase-23602)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.21133212778782 | 79 | Clue absent 23/105, present 34/79; direction +1. |
| Evaluation rate difference | pass | 0.25224358974359 | 65 | Clue absent 26/96, present 34/65; direction +1. |
| Matched evaluation difference | pass | 0.19894975534073 | 157 | Matched 157/161 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.23685897435897 | 65 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 23/105, present 34/79; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.23685897435897. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23602. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23601

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23599](#phase-23599) · [Earlier phase 20601](../../question_series/browse/water_erasure.md#phase-20601) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00089960519294191 | 52 | Ordinary brier. N=408, baseline 0.2505803684, candidate 0.2514799736. |
| Ordinary midpoint, log loss | fail | -0.0018262778273133 | 52 | Ordinary log. N=408, baseline 0.6943272951, candidate 0.6961535729. |
| Sphere midpoint, Brier loss | fail | -0.00090475870922502 | 52 | Sphere brier. N=408, baseline 0.2505838793, candidate 0.251488638. |
| Sphere midpoint, log loss | fail | -0.0018369671669951 | 52 | Sphere log. N=408, baseline 0.6943344164, candidate 0.6961713836. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=408, baseline 0.2505803684, candidate 0.2514799736. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=408, baseline 0.6943344164, candidate 0.6961713836. Score -0.0018369671669951. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23602

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23600](#phase-23600) · [Earlier phase 20602](../../question_series/browse/water_overlap.md#phase-20602) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00014720282690536 | 14 | Ordinary brier. N=161, baseline 0.2278162113, candidate 0.2276690085. |
| Ordinary midpoint, log loss | pass | 0.00074816542712364 | 14 | Ordinary log. N=161, baseline 0.6469642755, candidate 0.64621611. |
| Sphere midpoint, Brier loss | pass | 0.00024575755497841 | 14 | Sphere brier. N=161, baseline 0.2279486584, candidate 0.2277029009. |
| Sphere midpoint, log loss | pass | 0.0010020100185235 | 14 | Sphere log. N=161, baseline 0.647251319, candidate 0.646249309. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=161, baseline 0.2278162113, candidate 0.2276690085. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=161, baseline 0.647251319, candidate 0.646249309. Score 0.0010020100185235. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23603

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20603](../../question_series/browse/water_enrichment.md#phase-20603) · [Earlier phase 20603](../../question_series/browse/water_enrichment.md#phase-20603) (four_pass) · Follow [23604](#phase-23604) / [23605](#phase-23605)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0061217672533027 | 37 | Cross-fitted calibration. N=556, baseline 0.2449034774, candidate 0.2387817102. |
| Evaluation Brier loss | pass | 0.0083764820558564 | 54 | Evaluation. N=569, baseline 0.2353690496, candidate 0.2269925676. |
| Evaluation squared angular loss | pass | 0.018739985925049 | 54 | Evaluation angular loss. N=569, baseline 0.5891088808, candidate 0.5703688948. |
| Weakest evaluation block, Brier loss | fail | -0.0040831745911881 | 54 | Four block gains 0.01163673, 0.01915967, 0.008889158, -0.004083175. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2449034774, candidate 0.2387817102. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.01163673, 0.01915967, 0.008889158, -0.004083175. Score -0.0040831745911881. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23604 and 23605. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23604

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23603](#phase-23603) · [Earlier phase 20604](../../question_series/browse/water_compression.md#phase-20604) (four_fail) · Follow [23606](#phase-23606)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.17715871657199 | 181 | Clue absent 92/181, present 146/213; direction +1. |
| Evaluation rate difference | pass | 0.20066889632107 | 195 | Clue absent 105/195, present 170/230; direction +1. |
| Matched evaluation difference | pass | 0.15395275519115 | 425 | Matched 425/425 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.19554069119287 | 195 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 92/181, present 146/213; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.19554069119287. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23606. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23605

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23603](#phase-23603) · [Earlier phase 20605](../../question_series/browse/water_sphere.md#phase-20605) (mixed) · Follow [23607](#phase-23607)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23148148148148 | 54 | Clue absent 36/54, present 47/108; direction -1. |
| Evaluation rate difference | pass | 0.15633423180593 | 53 | Clue absent 31/53, present 39/91; direction -1. |
| Matched evaluation difference | pass | 0.20957613814757 | 136 | Matched 136/144 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.13746630727763 | 53 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 36/54, present 47/108; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.13746630727763. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23607. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23606

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23604](#phase-23604) · [Earlier phase 20606](../../question_series/browse/water_erasure.md#phase-20606) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00019977141877858 | 40 | Ordinary brier. N=425, baseline 0.223394578, candidate 0.2235943494. |
| Ordinary midpoint, log loss | fail | -0.0001799836811357 | 40 | Ordinary log. N=425, baseline 0.6387500872, candidate 0.6389300709. |
| Sphere midpoint, Brier loss | fail | -0.00013938808534913 | 40 | Sphere brier. N=425, baseline 0.2233459077, candidate 0.2234852958. |
| Sphere midpoint, log loss | fail | -3.9235003366889e-05 | 40 | Sphere log. N=425, baseline 0.6386432199, candidate 0.6386824549. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=425, baseline 0.223394578, candidate 0.2235943494. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=425, baseline 0.6386432199, candidate 0.6386824549. Score -3.9235003366889e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23607

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23605](#phase-23605) · [Earlier phase 20607](../../question_series/browse/water_overlap.md#phase-20607) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 144 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 144 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 144 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 144 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 144 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 144 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23608

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20608](../../question_series/browse/water_enrichment.md#phase-20608) · [Earlier phase 20608](../../question_series/browse/water_enrichment.md#phase-20608) (four_pass) · Follow [23609](#phase-23609) / [23610](#phase-23610)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0079603756116361 | 37 | Cross-fitted calibration. N=556, baseline 0.2477865708, candidate 0.2398261952. |
| Evaluation Brier loss | pass | 0.0075311278987747 | 54 | Evaluation. N=569, baseline 0.2473816372, candidate 0.2398505093. |
| Evaluation squared angular loss | pass | 0.018009615009606 | 54 | Evaluation angular loss. N=569, baseline 0.6111363845, candidate 0.5931267695. |
| Weakest evaluation block, Brier loss | pass | 0.0010578473388196 | 54 | Four block gains 0.02478876, 0.001057847, 0.009958854, 0.001369767. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2477865708, candidate 0.2398261952. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.02478876, 0.001057847, 0.009958854, 0.001369767. Score 0.0010578473388196. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23609 and 23610. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23609

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23608](#phase-23608) · [Earlier phase 20609](../../question_series/browse/water_compression.md#phase-20609) (four_fail) · Follow [23611](#phase-23611)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.20011412860218 | 181 | Clue absent 70/181, present 125/213; direction +1. |
| Evaluation rate difference | pass | 0.20702341137124 | 195 | Clue absent 69/195, present 129/230; direction +1. |
| Matched evaluation difference | pass | 0.17210673743181 | 425 | Matched 425/425 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.20189520624303 | 195 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 70/181, present 125/213; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.20189520624303. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23611. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23610

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23608](#phase-23608) · [Earlier phase 20610](../../question_series/browse/water_sphere.md#phase-20610) (four_pass) · Follow [23612](#phase-23612)

**Conclusion** · Supported — Calibration rate difference, Matched evaluation difference. Failed — Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23148148148148 | 54 | Clue absent 13/54, present 51/108; direction +1. |
| Evaluation rate difference | fail | 0.099937798051006 | 53 | Clue absent 18/53, present 40/91; direction +1. |
| Matched evaluation difference | pass | 0.11538461538462 | 136 | Matched 136/144 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.081069873522704 | 53 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Matched evaluation difference. Failed — Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 13/54, present 51/108; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.081069873522704. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23612. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 23611

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23609](#phase-23609) · [Earlier phase 20611](../../question_series/browse/water_erasure.md#phase-20611) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0014324939458305 | 63 | Ordinary brier. N=425, baseline 0.2419114062, candidate 0.2404789122. |
| Ordinary midpoint, log loss | pass | 0.0029144611769938 | 63 | Ordinary log. N=425, baseline 0.6769127814, candidate 0.6739983202. |
| Sphere midpoint, Brier loss | pass | 0.0014634223365955 | 63 | Sphere brier. N=425, baseline 0.2418797945, candidate 0.2404163721. |
| Sphere midpoint, log loss | pass | 0.0029785293094168 | 63 | Sphere log. N=425, baseline 0.6768487203, candidate 0.673870191. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=425, baseline 0.2419114062, candidate 0.2404789122. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=425, baseline 0.6768487203, candidate 0.673870191. Score 0.0029785293094168. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23612

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23610](#phase-23610) · [Earlier phase 20612](../../question_series/browse/water_overlap.md#phase-20612) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00069496804282376 | 10 | Ordinary brier. N=144, baseline 0.2383771926, candidate 0.2390721606. |
| Ordinary midpoint, log loss | fail | -0.0013467380918758 | 10 | Ordinary log. N=144, baseline 0.6695884619, candidate 0.6709352. |
| Sphere midpoint, Brier loss | fail | -0.00066384225641375 | 10 | Sphere brier. N=144, baseline 0.2384140415, candidate 0.2390778838. |
| Sphere midpoint, log loss | fail | -0.0012746921593144 | 10 | Sphere log. N=144, baseline 0.6696728525, candidate 0.6709475447. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=144, baseline 0.2383771926, candidate 0.2390721606. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=144, baseline 0.6696728525, candidate 0.6709475447. Score -0.0012746921593144. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23613

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20613](../../question_series/browse/water_enrichment.md#phase-20613) · [Earlier phase 20613](../../question_series/browse/water_enrichment.md#phase-20613) (four_pass) · Follow [23614](#phase-23614) / [23615](#phase-23615)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.010588094595231 | 26 | Cross-fitted calibration. N=556, baseline 0.244127976, candidate 0.2335398814. |
| Evaluation Brier loss | pass | 0.016915256534002 | 38 | Evaluation. N=569, baseline 0.237221395, candidate 0.2203061385. |
| Evaluation squared angular loss | pass | 0.035379485314476 | 38 | Evaluation angular loss. N=569, baseline 0.5921623701, candidate 0.5567828848. |
| Weakest evaluation block, Brier loss | pass | 0.010764318482865 | 38 | Four block gains 0.03690985, 0.01408656, 0.01160645, 0.01076432. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.244127976, candidate 0.2335398814. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03690985, 0.01408656, 0.01160645, 0.01076432. Score 0.010764318482865. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23614 and 23615. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23614

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23613](#phase-23613) · [Earlier phase 20614](../../question_series/browse/water_compression.md#phase-20614) (mixed) · Follow [23616](#phase-23616)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.22936110478792 | 191 | Clue absent 139/276, present 140/191; direction +1. |
| Evaluation rate difference | pass | 0.28403755868545 | 213 | Clue absent 127/254, present 167/213; direction +1. |
| Matched evaluation difference | pass | 0.28596166527283 | 467 | Matched 467/467 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.27934272300469 | 213 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 139/276, present 140/191; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.27934272300469. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23616. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23615

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23613](#phase-23613) · [Earlier phase 20615](../../question_series/browse/water_sphere.md#phase-20615) (mixed) · Follow [23617](#phase-23617)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13467492260062 | 38 | Clue absent 27/51, present 15/38; direction -1. |
| Evaluation rate difference | pass | 0.12142857142857 | 42 | Clue absent 33/60, present 18/42; direction -1. |
| Matched evaluation difference | pass | 0.13780176938072 | 95 | Matched 95/102 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.097619047619048 | 42 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Matched evaluation difference. Failed — Worst single label flip. Calibration rate difference. Clue absent 27/51, present 15/38; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.097619047619048. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23617. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23616

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23614](#phase-23614) · [Earlier phase 20616](../../question_series/browse/water_erasure.md#phase-20616) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00075087952516997 | 91 | Ordinary brier. N=467, baseline 0.2211030507, candidate 0.2203521711. |
| Ordinary midpoint, log loss | pass | 0.0031809775892657 | 91 | Ordinary log. N=467, baseline 0.6335161847, candidate 0.6303352072. |
| Sphere midpoint, Brier loss | pass | 0.001334860044357 | 91 | Sphere brier. N=467, baseline 0.2209313511, candidate 0.219596491. |
| Sphere midpoint, log loss | pass | 0.0047719556879694 | 91 | Sphere log. N=467, baseline 0.6331278439, candidate 0.6283558882. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=467, baseline 0.2211030507, candidate 0.2203521711. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=467, baseline 0.6331278439, candidate 0.6283558882. Score 0.0047719556879694. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23617

Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23615](#phase-23615) · [Earlier phase 20617](../../question_series/browse/water_overlap.md#phase-20617) (four_fail)

**Conclusion** · Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Compound answer **undetermined**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | insufficient | — | 3 | Ordinary brier. Scored 102 cases, minimum required support 3. |
| Ordinary midpoint, log loss | insufficient | — | 3 | Ordinary log. Scored 102 cases, minimum required support 3. |
| Sphere midpoint, Brier loss | insufficient | — | 3 | Sphere brier. Scored 102 cases, minimum required support 3. |
| Sphere midpoint, log loss | insufficient | — | 3 | Sphere log. Scored 102 cases, minimum required support 3. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Insufficient — Ordinary midpoint, Brier loss, Ordinary midpoint, log loss, Sphere midpoint, Brier loss, Sphere midpoint, log loss. Ordinary midpoint, Brier loss. Ordinary brier. Scored 102 cases, minimum required support 3. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [shell angular spread above the calibration median]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Insufficient. Sphere log. Scored 102 cases, minimum required support 3. |
| **Can** | Can the complete claim be supported here, and which question follows? | Undetermined. This is a terminal measurement question in the registered tree. |

Ordinary decision code 80. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, 0.33333333333333).

## Phase 23618

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20618](../../question_series/browse/water_enrichment.md#phase-20618) · [Earlier phase 20618](../../question_series/browse/water_enrichment.md#phase-20618) (four_pass) · Follow [23619](#phase-23619) / [23620](#phase-23620)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.013700590539023 | 26 | Cross-fitted calibration. N=556, baseline 0.2464264643, candidate 0.2327258738. |
| Evaluation Brier loss | pass | 0.012641068919715 | 38 | Evaluation. N=569, baseline 0.2436115135, candidate 0.2309704446. |
| Evaluation squared angular loss | pass | 0.029566871742276 | 38 | Evaluation angular loss. N=569, baseline 0.6036010314, candidate 0.5740341596. |
| Weakest evaluation block, Brier loss | pass | 0.00096832621284809 | 38 | Four block gains 0.0009683262, 0.02625306, 0.00453674, 0.01242042. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2464264643, candidate 0.2327258738. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0009683262, 0.02625306, 0.00453674, 0.01242042. Score 0.00096832621284809. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23619 and 23620. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23619

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23618](#phase-23618) · [Earlier phase 20619](../../question_series/browse/water_compression.md#phase-20619) (four_fail) · Follow [23621](#phase-23621)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.23858031717126 | 191 | Clue absent 109/276, present 121/191; direction +1. |
| Evaluation rate difference | pass | 0.19709068056634 | 213 | Clue absent 99/254, present 125/213; direction +1. |
| Matched evaluation difference | pass | 0.19489139100927 | 467 | Matched 467/467 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.19239584488559 | 213 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 109/276, present 121/191; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.19239584488559. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23621. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23620

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23618](#phase-23618) · [Earlier phase 20620](../../question_series/browse/water_sphere.md#phase-20620) (four_pass) · Follow [23622](#phase-23622)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.30392156862745 | 38 | Clue absent 10/51, present 19/38; direction +1. |
| Evaluation rate difference | pass | 0.35714285714286 | 42 | Clue absent 10/60, present 22/42; direction +1. |
| Matched evaluation difference | pass | 0.3783175888439 | 95 | Matched 95/102 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.33333333333333 | 42 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 10/51, present 19/38; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.33333333333333. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23622. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23621

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23619](#phase-23619) · [Earlier phase 20621](../../question_series/browse/water_erasure.md#phase-20621) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0016277455104664 | 91 | Ordinary brier. N=467, baseline 0.2418115306, candidate 0.2434392761. |
| Ordinary midpoint, log loss | fail | -0.0032664472916919 | 91 | Ordinary log. N=467, baseline 0.6767110494, candidate 0.6799774967. |
| Sphere midpoint, Brier loss | fail | -0.001636844061723 | 91 | Sphere brier. N=467, baseline 0.2417817892, candidate 0.2434186333. |
| Sphere midpoint, log loss | fail | -0.0032844580333156 | 91 | Sphere log. N=467, baseline 0.6766507131, candidate 0.6799351711. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=467, baseline 0.2418115306, candidate 0.2434392761. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=467, baseline 0.6766507131, candidate 0.6799351711. Score -0.0032844580333156. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23622

Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23620](#phase-23620) · [Earlier phase 20622](../../question_series/browse/water_overlap.md#phase-20622) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.002147536234569 | 10 | Ordinary brier. N=102, baseline 0.1950528803, candidate 0.1972004166. |
| Ordinary midpoint, log loss | fail | -0.0046386164146677 | 10 | Ordinary log. N=102, baseline 0.576101503, candidate 0.5807401194. |
| Sphere midpoint, Brier loss | fail | -0.0020950998482009 | 10 | Sphere brier. N=102, baseline 0.1948970043, candidate 0.1969921042. |
| Sphere midpoint, log loss | fail | -0.0045383069624723 | 10 | Sphere log. N=102, baseline 0.5756369726, candidate 0.5801752796. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · at least one of [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=102, baseline 0.1950528803, candidate 0.1972004166. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=102, baseline 0.5756369726, candidate 0.5801752796. Score -0.0045383069624723. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).
