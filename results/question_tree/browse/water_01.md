# Water exchange around an ion pair · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 23473

Does the two-snapshot high-occupancy rule still mark greater water replacement around sodium in the independently generated NavMs trajectory?

[Parent 20473](../../question_series/browse/water_enrichment.md#phase-20473) · [Earlier phase 20473](../../question_series/browse/water_enrichment.md#phase-20473) (four_pass) · Follow [23474](#phase-23474) / [23475](#phase-23475)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Early sodium rate difference | pass | 0.28896856320103 | 411 | Early. Other 1504/2441, high occupancy 372/411. |
| Late sodium rate difference | pass | 0.28106662166 | 459 | Late. Other 1564/2401, high occupancy 428/459. |
| Matched within sodium ions | pass | 0.15177433479646 | 2289 | Matched 2289/2860 later cases within 73 sodium ions. |
| Weakest single-ion omission | pass | 0.27268981791863 | 448 | Lowest remaining rate difference across 91 single-ion omissions. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Topology-indexed sodium ions, chloride ions and water oxygens in the independent NavMs simulation. |
| **What** | What specific proposition does this phase test? | Does the two-snapshot high-occupancy rule still mark greater water replacement around sodium in the independently generated NavMs trajectory? |
| **Where** | Where is the comparison made and which cases enter? | Within a 3.2 Å water shell and 60° cone aimed at the same named chloride across both frames, throughout the membrane-containing box. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Early sodium rate difference. Early. Other 1504/2441, high occupancy 372/411. |
| **When** | When were the measurements or evaluation partitions defined? | Use 64 adjacent 50-ps pairs per species. Early/late divides the sodium pairs into two groups of 32. |
| **How** | How was this proposition tested? | Compare replacement fractions with high occupancy and without it, within time periods, within sodium IDs and after removing one ion. Transfer high occupancy from the original salt-water trajectory to independently generated sodium coordinates. |
| **If** | If any one late sodium ion is removed, does the comparison survive? | Pass. Lowest remaining rate difference across 91 single-ion omissions. Score 0.27268981791863. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23474 and 23475. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23474

When the high-occupancy rule holds, do sodium's two directional cones share more water identities than expected from full-shell persistence alone?

[Parent 23473](#phase-23473) · [Earlier phase 20474](../../question_series/browse/water_compression.md#phase-20474) (four_fail) · Follow [23476](#phase-23476)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Early excess water retention | pass | 0.11785628768945 | 411 | Early. N=411, observed mean 0.3576642, mixing mean 0.2398079. |
| Late excess water retention | pass | 0.093802879176362 | 459 | Late. N=459, observed mean 0.3115468, mixing mean 0.217744. |
| Equal weight per late ion | pass | 0.058898589171296 | 369 | 369/459 later cases, 54 ions weighted equally. |
| Weakest late time block | pass | 0.061832420283748 | 113 | Four late-block excesses 0.0995724, 0.06183242, 0.06634218, 0.1466901. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Topology-indexed sodium ions, chloride ions and water oxygens in the independent NavMs simulation. |
| **What** | What specific proposition does this phase test? | When the high-occupancy rule holds, do sodium's two directional cones share more water identities than expected from full-shell persistence alone? |
| **Where** | Where is the comparison made and which cases enter? | Within a 3.2 Å water shell and 60° cone aimed at the same named chloride across both frames, throughout the membrane-containing box. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Early excess water retention. Early. N=411, observed mean 0.3576642, mixing mean 0.2398079. |
| **When** | When were the measurements or evaluation partitions defined? | Use 64 adjacent 50-ps pairs per species. Early/late divides the sodium pairs into two groups of 32. |
| **How** | How was this proposition tested? | Subtract the expected shared cone-water count under independent mixing within the two observed full shells from the observed shared count. Condition on high occupancy present and hold the full-shell overlap fixed. |
| **If** | If the weakest late time block is used, is excess retention still present? | Pass. Four late-block excesses 0.0995724, 0.06183242, 0.06634218, 0.1466901. Score 0.061832420283748. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23476. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23475

When the high-occupancy rule is absent, do sodium's two directional cones share more water identities than expected from full-shell persistence alone?

[Parent 23473](#phase-23473) · [Earlier phase 20475](../../question_series/browse/water_sphere.md#phase-20475) (four_pass) · Follow [23477](#phase-23477)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Early excess water retention | pass | 0.084016259924699 | 2441 | Early. N=2441, observed mean 0.1769766, mixing mean 0.09296039. |
| Late excess water retention | pass | 0.071248801755882 | 2401 | Late. N=2401, observed mean 0.1541025, mixing mean 0.08285366. |
| Equal weight per late ion | pass | 0.066387477033859 | 2401 | 2401/2401 later cases, 91 ions weighted equally. |
| Weakest late time block | pass | 0.055917078528281 | 595 | Four late-block excesses 0.07001187, 0.05591708, 0.08400966, 0.0752318. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Topology-indexed sodium ions, chloride ions and water oxygens in the independent NavMs simulation. |
| **What** | What specific proposition does this phase test? | When the high-occupancy rule is absent, do sodium's two directional cones share more water identities than expected from full-shell persistence alone? |
| **Where** | Where is the comparison made and which cases enter? | Within a 3.2 Å water shell and 60° cone aimed at the same named chloride across both frames, throughout the membrane-containing box. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Early excess water retention. Early. N=2441, observed mean 0.1769766, mixing mean 0.09296039. |
| **When** | When were the measurements or evaluation partitions defined? | Use 64 adjacent 50-ps pairs per species. Early/late divides the sodium pairs into two groups of 32. |
| **How** | How was this proposition tested? | Subtract the expected shared cone-water count under independent mixing within the two observed full shells from the observed shared count. Condition on high occupancy absent and hold the full-shell overlap fixed. |
| **If** | If the weakest late time block is used, is excess retention still present? | Pass. Four late-block excesses 0.07001187, 0.05591708, 0.08400966, 0.0752318. Score 0.055917078528281. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23477. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23476

Within high-occupancy cases, does the earlier full-shell count improve sodium-to-potassium transfer of replacement forecasts under both geometries and losses?

[Parent 23474](#phase-23474) · [Earlier phase 20476](../../question_series/browse/water_erasure.md#phase-20476) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00090367598971302 | 239 | Ordinary brier. N=1251, baseline 0.01727084129, candidate 0.0163671653. |
| Ordinary midpoint, log loss | pass | 0.01437150714854 | 239 | Ordinary log. N=1251, baseline 0.1154797699, candidate 0.1011082627. |
| Sphere midpoint, Brier loss | pass | 0.0015623788588764 | 239 | Sphere brier. N=1251, baseline 0.01727084129, candidate 0.01570846243. |
| Sphere midpoint, log loss | pass | 0.019045679707148 | 239 | Sphere log. N=1251, baseline 0.1154797699, candidate 0.09643409018. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Topology-indexed sodium and potassium ions and water oxygens in two independent species-specific NavMs runs. |
| **What** | What specific proposition does this phase test? | Within high-occupancy cases, does the earlier full-shell count improve sodium-to-potassium transfer of replacement forecasts under both geometries and losses? |
| **Where** | Where is the comparison made and which cases enter? | Within a 3.2 Å water shell and 60° cone aimed at the same named chloride across both frames, throughout the membrane-containing box. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1251, baseline 0.01727084129, candidate 0.0163671653. |
| **When** | When were the measurements or evaluation partitions defined? | Fit across the 64 sodium pairs and evaluate across the 64 potassium pairs, each 50 ps apart. |
| **How** | How was this proposition tested? | Fit the earlier-shell-size rule on sodium. Score branch-matched potassium cases against the sodium frequency baseline using both midpoints and both losses. Fit 870 sodium cases; score 1251 potassium cases with the same occupancy branch. |
| **If** | If sodium estimates are scored on potassium using sphere pooling and log loss, do they help? | Pass. Sphere log. N=1251, baseline 0.1154797699, candidate 0.09643409018. Score 0.019045679707148. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23477

Outside high-occupancy cases, does the earlier full-shell count improve sodium-to-potassium transfer of replacement forecasts under both geometries and losses?

[Parent 23475](#phase-23475) · [Earlier phase 20477](../../question_series/browse/water_overlap.md#phase-20477) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.031435694967191 | 2200 | Ordinary brier. N=4290, baseline 0.2019532411, candidate 0.1705175461. |
| Ordinary midpoint, log loss | pass | 0.074227481728514 | 2200 | Ordinary log. N=4290, baseline 0.5951141576, candidate 0.5208866759. |
| Sphere midpoint, Brier loss | pass | 0.033485431417437 | 2200 | Sphere brier. N=4290, baseline 0.2019532411, candidate 0.1684678097. |
| Sphere midpoint, log loss | pass | 0.08013652175932 | 2200 | Sphere log. N=4290, baseline 0.5951141576, candidate 0.5149776358. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Topology-indexed sodium and potassium ions and water oxygens in two independent species-specific NavMs runs. |
| **What** | What specific proposition does this phase test? | Outside high-occupancy cases, does the earlier full-shell count improve sodium-to-potassium transfer of replacement forecasts under both geometries and losses? |
| **Where** | Where is the comparison made and which cases enter? | Within a 3.2 Å water shell and 60° cone aimed at the same named chloride across both frames, throughout the membrane-containing box. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=4290, baseline 0.2019532411, candidate 0.1705175461. |
| **When** | When were the measurements or evaluation partitions defined? | Fit across the 64 sodium pairs and evaluate across the 64 potassium pairs, each 50 ps apart. |
| **How** | How was this proposition tested? | Fit the earlier-shell-size rule on sodium. Score branch-matched potassium cases against the sodium frequency baseline using both midpoints and both losses. Fit 4842 sodium cases; score 4290 potassium cases with the same occupancy branch. |
| **If** | If sodium estimates are scored on potassium using sphere pooling and log loss, do they help? | Pass. Sphere log. N=4290, baseline 0.5951141576, candidate 0.5149776358. Score 0.08013652175932. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23478

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [at least two current cone waters]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20478](../../question_series/browse/water_enrichment.md#phase-20478) · [Earlier phase 20478](../../question_series/browse/water_enrichment.md#phase-20478) (four_pass) · Follow [23479](#phase-23479) / [23480](#phase-23480)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00095981632074613 | 27 | Cross-fitted calibration. N=556, baseline 0.2356716634, candidate 0.2347118471. |
| Evaluation Brier loss | fail | -0.0031359279748067 | 39 | Evaluation. N=569, baseline 0.2335609296, candidate 0.2366968576. |
| Evaluation squared angular loss | fail | -0.0046584568728901 | 39 | Evaluation angular loss. N=569, baseline 0.5820445194, candidate 0.5867029763. |
| Weakest evaluation block, Brier loss | fail | -0.0052435355913499 | 39 | Four block gains -0.005243536, -0.005219728, 0.004122185, -0.00468146. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [at least two current cone waters]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2356716634, candidate 0.2347118471. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [positive mean water projection toward the chloride]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.005243536, -0.005219728, 0.004122185, -0.00468146. Score -0.0052435355913499. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23479 and 23480. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23479

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23478](#phase-23478) · [Earlier phase 20479](../../question_series/browse/water_compression.md#phase-20479) (four_fail) · Follow [23481](#phase-23481)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference. Failed — Calibration rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.060123784261715 | 39 | Clue absent 25/39, present 61/87; direction +1. |
| Evaluation rate difference | pass | 0.11509433962264 | 53 | Clue absent 31/53, present 63/90; direction +1. |
| Matched evaluation difference | pass | 0.13962264150943 | 141 | Matched 141/143 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.09622641509434 | 53 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference. Failed — Calibration rate difference, Worst single label flip. Calibration rate difference. Clue absent 25/39, present 61/87; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [positive mean water projection toward the chloride], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.09622641509434. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23481. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 23480

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23478](#phase-23478) · [Earlier phase 20480](../../question_series/browse/water_sphere.md#phase-20480) (four_pass) · Follow [23482](#phase-23482)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.080595107703541 | 166 | Clue absent 98/264, present 75/166; direction +1. |
| Evaluation rate difference | fail | -0.084834817905063 | 181 | Clue absent 102/245, present 60/181; direction +1. |
| Matched evaluation difference | fail | -0.085059568549742 | 426 | Matched 426/426 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.090359679783516 | 181 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 98/264, present 75/166; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [positive mean water projection toward the chloride], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.090359679783516. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23482. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23481

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23479](#phase-23479) · [Earlier phase 20481](../../question_series/browse/water_erasure.md#phase-20481) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0018366232021834 | 30 | Ordinary brier. N=143, baseline 0.2242677896, candidate 0.2261044128. |
| Ordinary midpoint, log loss | fail | -0.0041821180027191 | 30 | Ordinary log. N=143, baseline 0.6405698234, candidate 0.6447519414. |
| Sphere midpoint, Brier loss | fail | -0.0018285403862542 | 30 | Sphere brier. N=143, baseline 0.2242766704, candidate 0.2261052108. |
| Sphere midpoint, log loss | fail | -0.0041642535449843 | 30 | Sphere log. N=143, baseline 0.6405895449, candidate 0.6447537984. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=143, baseline 0.2242677896, candidate 0.2261044128. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [six or more waters in the full shell]. Third clue [positive mean water projection toward the chloride]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=143, baseline 0.6405895449, candidate 0.6447537984. Score -0.0041642535449843. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23482

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23480](#phase-23480) · [Earlier phase 20482](../../question_series/browse/water_overlap.md#phase-20482) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0025896906300627 | 166 | Ordinary brier. N=426, baseline 0.2383013627, candidate 0.2357116721. |
| Ordinary midpoint, log loss | pass | 0.0053589542748002 | 166 | Ordinary log. N=426, baseline 0.6696553484, candidate 0.6642963941. |
| Sphere midpoint, Brier loss | pass | 0.0025851353704507 | 166 | Sphere brier. N=426, baseline 0.2382958364, candidate 0.2357107011. |
| Sphere midpoint, log loss | pass | 0.0053498184462613 | 166 | Sphere log. N=426, baseline 0.6696441794, candidate 0.664294361. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [at least two current cone waters]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=426, baseline 0.2383013627, candidate 0.2357116721. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [shell angular spread above the calibration median]. Third clue [positive mean water projection toward the chloride]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=426, baseline 0.6696441794, candidate 0.664294361. Score 0.0053498184462613. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23483

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20483](../../question_series/browse/water_enrichment.md#phase-20483) · [Earlier phase 20483](../../question_series/browse/water_enrichment.md#phase-20483) (four_pass) · Follow [23484](#phase-23484) / [23485](#phase-23485)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.011212698727573 | 45 | Cross-fitted calibration. N=556, baseline 0.2403390701, candidate 0.2291263713. |
| Evaluation Brier loss | pass | 0.010704089392866 | 65 | Evaluation. N=569, baseline 0.2269091235, candidate 0.2162050341. |
| Evaluation squared angular loss | pass | 0.030261828029409 | 65 | Evaluation angular loss. N=569, baseline 0.5721661094, candidate 0.5419042814. |
| Weakest evaluation block, Brier loss | pass | 0.0032936734172423 | 65 | Four block gains 0.004675677, 0.0209805, 0.01295072, 0.003293673. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2403390701, candidate 0.2291263713. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.004675677, 0.0209805, 0.01295072, 0.003293673. Score 0.0032936734172423. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23484 and 23485. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23484

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23483](#phase-23483) · [Earlier phase 20484](../../question_series/browse/water_compression.md#phase-20484) (mixed) · Follow [23486](#phase-23486)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.41842948717949 | 65 | Clue absent 29/65, present 83/96; direction +1. |
| Evaluation rate difference | pass | 0.35878220140515 | 70 | Clue absent 38/70, present 110/122; direction +1. |
| Matched evaluation difference | pass | 0.36355670473318 | 192 | Matched 192/192 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.34449648711944 | 70 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 29/65, present 83/96; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.34449648711944. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23486. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23485

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23483](#phase-23483) · [Earlier phase 20485](../../question_series/browse/water_sphere.md#phase-20485) (mixed) · Follow [23487](#phase-23487)

**Conclusion** · Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.093464052287582 | 170 | Clue absent 99/170, present 110/225; direction -1. |
| Evaluation rate difference | fail | 0.053074360566879 | 178 | Clue absent 98/178, present 99/199; direction -1. |
| Matched evaluation difference | pass | 0.11302371611202 | 377 | Matched 377/377 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.047456383038789 | 178 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Matched evaluation difference. Failed — Calibration rate difference, Evaluation rate difference, Worst single label flip. Calibration rate difference. Clue absent 99/170, present 110/225; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.047456383038789. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23487. |

Ordinary decision code 3. Equivalent UAD sphere point (0, 0.65753424657534, -0.75342465753425).

## Phase 23486

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23484](#phase-23484) · [Earlier phase 20486](../../question_series/browse/water_erasure.md#phase-20486) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0035751335710583 | 13 | Ordinary brier. N=192, baseline 0.1568823424, candidate 0.160457476. |
| Ordinary midpoint, log loss | fail | -0.0085858476727463 | 13 | Ordinary log. N=192, baseline 0.489995591, candidate 0.4985814386. |
| Sphere midpoint, Brier loss | fail | -0.0035998343257469 | 13 | Sphere brier. N=192, baseline 0.1560324309, candidate 0.1596322653. |
| Sphere midpoint, log loss | fail | -0.0082130873545787 | 13 | Sphere log. N=192, baseline 0.4874716639, candidate 0.4956847512. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=192, baseline 0.1568823424, candidate 0.160457476. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=192, baseline 0.4874716639, candidate 0.4956847512. Score -0.0082130873545787. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23487

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23485](#phase-23485) · [Earlier phase 20487](../../question_series/browse/water_overlap.md#phase-20487) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.003262181093508 | 170 | Ordinary brier. N=377, baseline 0.2488707611, candidate 0.2521329422. |
| Ordinary midpoint, log loss | fail | -0.0065467148721118 | 170 | Ordinary log. N=377, baseline 0.6908848557, candidate 0.6974315706. |
| Sphere midpoint, Brier loss | fail | -0.0032634825823031 | 170 | Sphere brier. N=377, baseline 0.2488712149, candidate 0.2521346974. |
| Sphere midpoint, log loss | fail | -0.006549347353437 | 170 | Sphere log. N=377, baseline 0.6908857724, candidate 0.6974351197. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=377, baseline 0.2488707611, candidate 0.2521329422. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=377, baseline 0.6908857724, candidate 0.6974351197. Score -0.006549347353437. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23488

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20488](../../question_series/browse/water_enrichment.md#phase-20488) · [Earlier phase 20488](../../question_series/browse/water_enrichment.md#phase-20488) (four_pass) · Follow [23489](#phase-23489) / [23490](#phase-23490)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0084200808024995 | 45 | Cross-fitted calibration. N=556, baseline 0.2399713657, candidate 0.2315512849. |
| Evaluation Brier loss | pass | 0.0046547173948513 | 65 | Evaluation. N=569, baseline 0.2376456195, candidate 0.2329909021. |
| Evaluation squared angular loss | pass | 0.01357516743092 | 65 | Evaluation angular loss. N=569, baseline 0.5909780128, candidate 0.5774028454. |
| Weakest evaluation block, Brier loss | fail | -0.0016444578351616 | 65 | Four block gains 0.01839105, -0.001644458, 0.006749486, 0.0007186416. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2399713657, candidate 0.2315512849. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.01839105, -0.001644458, 0.006749486, 0.0007186416. Score -0.0016444578351616. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23489 and 23490. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23489

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23488](#phase-23488) · [Earlier phase 20489](../../question_series/browse/water_compression.md#phase-20489) (incomplete) · Follow [23491](#phase-23491)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13862179487179 | 65 | Clue absent 35/65, present 65/96; direction +1. |
| Evaluation rate difference | pass | 0.23747072599532 | 70 | Clue absent 31/70, present 83/122; direction +1. |
| Matched evaluation difference | pass | 0.18876319758673 | 192 | Matched 192/192 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.2231850117096 | 70 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 35/65, present 65/96; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.2231850117096. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23491. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23490

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23488](#phase-23488) · [Earlier phase 20490](../../question_series/browse/water_sphere.md#phase-20490) (four_pass) · Follow [23492](#phase-23492)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.21098039215686 | 170 | Clue absent 48/170, present 111/225; direction +1. |
| Evaluation rate difference | pass | 0.11755406244707 | 178 | Clue absent 56/178, present 86/199; direction +1. |
| Matched evaluation difference | pass | 0.14863525139732 | 377 | Matched 377/377 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.11193608491898 | 178 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 48/170, present 111/225; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.11193608491898. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23492. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23491

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23489](#phase-23489) · [Earlier phase 20491](../../question_series/browse/water_erasure.md#phase-20491) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0031343457961599 | 13 | Ordinary brier. N=192, baseline 0.2355885654, candidate 0.2324542196. |
| Ordinary midpoint, log loss | pass | 0.0067055756980331 | 13 | Ordinary log. N=192, baseline 0.6636432795, candidate 0.6569377038. |
| Sphere midpoint, Brier loss | pass | 0.0031704329133387 | 13 | Sphere brier. N=192, baseline 0.2356061085, candidate 0.2324356756. |
| Sphere midpoint, log loss | pass | 0.0067894574119223 | 13 | Sphere log. N=192, baseline 0.6636778571, candidate 0.6568883997. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=192, baseline 0.2355885654, candidate 0.2324542196. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=192, baseline 0.6636778571, candidate 0.6568883997. Score 0.0067894574119223. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23492

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23490](#phase-23490) · [Earlier phase 20492](../../question_series/browse/water_overlap.md#phase-20492) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0015097942227314 | 37 | Ordinary brier. N=377, baseline 0.2318623575, candidate 0.2333721517. |
| Ordinary midpoint, log loss | fail | -0.0031769745802741 | 37 | Ordinary log. N=377, baseline 0.6561689018, candidate 0.6593458763. |
| Sphere midpoint, Brier loss | fail | -0.0015351422185423 | 37 | Sphere brier. N=377, baseline 0.2318256898, candidate 0.233360832. |
| Sphere midpoint, log loss | fail | -0.0032345462887879 | 37 | Sphere log. N=377, baseline 0.6560882137, candidate 0.65932276. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=377, baseline 0.2318623575, candidate 0.2333721517. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=377, baseline 0.6560882137, candidate 0.65932276. Score -0.0032345462887879. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23493

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20493](../../question_series/browse/water_enrichment.md#phase-20493) · [Earlier phase 20493](../../question_series/browse/water_enrichment.md#phase-20493) (four_pass) · Follow [23494](#phase-23494) / [23495](#phase-23495)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0078210770017054 | 15 | Cross-fitted calibration. N=556, baseline 0.2310595907, candidate 0.2232385137. |
| Evaluation Brier loss | pass | 0.00015004077123409 | 23 | Evaluation. N=569, baseline 0.2263653863, candidate 0.2262153455. |
| Evaluation squared angular loss | pass | 0.0070969168998893 | 23 | Evaluation angular loss. N=569, baseline 0.5650226031, candidate 0.5579256862. |
| Weakest evaluation block, Brier loss | fail | -0.0048840140893858 | 23 | Four block gains 0.003306292, 0.00444438, -0.001267601, -0.004884014. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2310595907, candidate 0.2232385137. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.003306292, 0.00444438, -0.001267601, -0.004884014. Score -0.0048840140893858. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23494 and 23495. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23494

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23493](#phase-23493) · [Earlier phase 20494](../../question_series/browse/water_compression.md#phase-20494) (four_fail) · Follow [23496](#phase-23496)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.49625187406297 | 23 | Clue absent 10/23, present 81/87; direction +1. |
| Evaluation rate difference | pass | 0.29285714285714 | 28 | Clue absent 17/28, present 81/90; direction +1. |
| Matched evaluation difference | pass | 0.28144078144078 | 114 | Matched 114/118 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.25714285714286 | 28 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 10/23, present 81/87; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.25714285714286. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23496. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23495

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23493](#phase-23493) · [Earlier phase 20495](../../question_series/browse/water_sphere.md#phase-20495) (four_pass) · Follow [23497](#phase-23497)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.077971294952427 | 212 | Clue absent 118/212, present 112/234; direction -1. |
| Evaluation rate difference | fail | -0.013203463203463 | 220 | Clue absent 119/220, present 128/231; direction -1. |
| Matched evaluation difference | fail | 0.0048941795522792 | 451 | Matched 451/451 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.017748917748918 | 220 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 118/212, present 112/234; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.017748917748918. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23497. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23496

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23494](#phase-23494) · [Earlier phase 20496](../../question_series/browse/water_erasure.md#phase-20496) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0013268882513906 | 10 | Ordinary brier. N=118, baseline 0.1258441448, candidate 0.1245172566. |
| Ordinary midpoint, log loss | pass | 0.0021107872285447 | 10 | Ordinary log. N=118, baseline 0.409493473, candidate 0.4073826858. |
| Sphere midpoint, Brier loss | pass | 0.0012658564785589 | 10 | Sphere brier. N=118, baseline 0.1258563594, candidate 0.124590503. |
| Sphere midpoint, log loss | pass | 0.0018469517358979 | 10 | Sphere log. N=118, baseline 0.409120896, candidate 0.4072739443. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=118, baseline 0.1258441448, candidate 0.1245172566. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=118, baseline 0.409120896, candidate 0.4072739443. Score 0.0018469517358979. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23497

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23495](#phase-23495) · [Earlier phase 20497](../../question_series/browse/water_overlap.md#phase-20497) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00056304149109324 | 212 | Ordinary brier. N=451, baseline 0.2493551042, candidate 0.2487920627. |
| Ordinary midpoint, log loss | pass | 0.0011252107068387 | 212 | Ordinary log. N=451, baseline 0.6918557, candidate 0.6907304893. |
| Sphere midpoint, Brier loss | pass | 0.00056304820486422 | 212 | Sphere brier. N=451, baseline 0.2493550729, candidate 0.2487920247. |
| Sphere midpoint, log loss | pass | 0.0011252227323325 | 212 | Sphere log. N=451, baseline 0.6918556359, candidate 0.6907304131. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=451, baseline 0.2493551042, candidate 0.2487920627. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [shell angular spread above the calibration median]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=451, baseline 0.6918556359, candidate 0.6907304131. Score 0.0011252227323325. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23498

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20498](../../question_series/browse/water_enrichment.md#phase-20498) · [Earlier phase 20498](../../question_series/browse/water_enrichment.md#phase-20498) (four_pass) · Follow [23499](#phase-23499) / [23500](#phase-23500)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0036548458137313 | 15 | Cross-fitted calibration. N=556, baseline 0.2387935039, candidate 0.2351386581. |
| Evaluation Brier loss | pass | 0.0046652782937328 | 23 | Evaluation. N=569, baseline 0.2397813245, candidate 0.2351160462. |
| Evaluation squared angular loss | pass | 0.010895511295485 | 23 | Evaluation angular loss. N=569, baseline 0.5939781359, candidate 0.5830826246. |
| Weakest evaluation block, Brier loss | pass | 0.00015381767028175 | 23 | Four block gains 0.01500955, 0.0001538177, 0.00494744, 0.002339651. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2387935039, candidate 0.2351386581. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01500955, 0.0001538177, 0.00494744, 0.002339651. Score 0.00015381767028175. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23499 and 23500. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23499

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23498](#phase-23498) · [Earlier phase 20499](../../question_series/browse/water_compression.md#phase-20499) (four_fail) · Follow [23501](#phase-23501)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13593203398301 | 23 | Clue absent 13/23, present 61/87; direction +1. |
| Evaluation rate difference | pass | 0.30714285714286 | 28 | Clue absent 11/28, present 63/90; direction +1. |
| Matched evaluation difference | pass | 0.27884615384615 | 114 | Matched 114/118 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.27142857142857 | 28 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 13/23, present 61/87; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.27142857142857. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23501. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23500

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23498](#phase-23498) · [Earlier phase 20500](../../question_series/browse/water_sphere.md#phase-20500) (four_pass) · Follow [23502](#phase-23502)

**Conclusion** · Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Failed — Matched evaluation difference. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.16126431220771 | 212 | Clue absent 70/212, present 115/234; direction +1. |
| Evaluation rate difference | pass | 0.11341991341991 | 220 | Clue absent 76/220, present 106/231; direction +1. |
| Matched evaluation difference | fail | 0.093757378708094 | 451 | Matched 451/451 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.10887445887446 | 220 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference, Evaluation rate difference, Worst single label flip. Failed — Matched evaluation difference. Calibration rate difference. Clue absent 70/212, present 115/234; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.10887445887446. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23502. |

Ordinary decision code 37. Equivalent UAD sphere point (0.79012345679012, 0.19753086419753, -0.58024691358025).

## Phase 23501

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23499](#phase-23499) · [Earlier phase 20501](../../question_series/browse/water_erasure.md#phase-20501) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0039496207267519 | 10 | Ordinary brier. N=118, baseline 0.2288426446, candidate 0.2248930239. |
| Ordinary midpoint, log loss | pass | 0.0083893879742889 | 10 | Ordinary log. N=118, baseline 0.6495563335, candidate 0.6411669456. |
| Sphere midpoint, Brier loss | pass | 0.0039297987777467 | 10 | Sphere brier. N=118, baseline 0.2289192568, candidate 0.224989458. |
| Sphere midpoint, log loss | pass | 0.0083585090852364 | 10 | Sphere log. N=118, baseline 0.6497180895, candidate 0.6413595805. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=118, baseline 0.2288426446, candidate 0.2248930239. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=118, baseline 0.6497180895, candidate 0.6413595805. Score 0.0083585090852364. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23502

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23500](#phase-23500) · [Earlier phase 20502](../../question_series/browse/water_overlap.md#phase-20502) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00044246609694149 | 44 | Ordinary brier. N=451, baseline 0.2378688918, candidate 0.2374264257. |
| Ordinary midpoint, log loss | pass | 0.0010043697229201 | 44 | Ordinary log. N=451, baseline 0.6685567484, candidate 0.6675523786. |
| Sphere midpoint, Brier loss | pass | 0.00046656468602782 | 44 | Sphere brier. N=451, baseline 0.2378568677, candidate 0.237390303. |
| Sphere midpoint, log loss | pass | 0.0010581090409251 | 44 | Sphere log. N=451, baseline 0.6685309365, candidate 0.6674728275. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=451, baseline 0.2378688918, candidate 0.2374264257. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [six or more waters in the full shell]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=451, baseline 0.6685309365, candidate 0.6674728275. Score 0.0010581090409251. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23503

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20503](../../question_series/browse/water_enrichment.md#phase-20503) · [Earlier phase 20503](../../question_series/browse/water_enrichment.md#phase-20503) (four_pass) · Follow [23504](#phase-23504) / [23505](#phase-23505)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.012410632734009 | 37 | Cross-fitted calibration. N=556, baseline 0.2474156306, candidate 0.2350049979. |
| Evaluation Brier loss | pass | 0.011476912910387 | 55 | Evaluation. N=569, baseline 0.2378174623, candidate 0.2263405494. |
| Evaluation squared angular loss | pass | 0.028760531812275 | 55 | Evaluation angular loss. N=569, baseline 0.5933738968, candidate 0.564613365. |
| Weakest evaluation block, Brier loss | pass | 0.00026414268600325 | 55 | Four block gains 0.01949454, 0.02372876, 0.0002641427, 0.002460898. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2474156306, candidate 0.2350049979. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.01949454, 0.02372876, 0.0002641427, 0.002460898. Score 0.00026414268600325. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23504 and 23505. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23504

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23503](#phase-23503) · [Earlier phase 20504](../../question_series/browse/water_compression.md#phase-20504) (four_fail) · Follow [23506](#phase-23506)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.4974921630094 | 55 | Clue absent 21/55, present 51/58; direction +1. |
| Evaluation rate difference | pass | 0.45330490405117 | 67 | Clue absent 32/70, present 61/67; direction +1. |
| Matched evaluation difference | pass | 0.42765918627988 | 137 | Matched 137/137 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.43837953091684 | 67 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 21/55, present 51/58; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.43837953091684. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23506. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23505

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23503](#phase-23503) · [Earlier phase 20505](../../question_series/browse/water_sphere.md#phase-20505) (mixed) · Follow [23507](#phase-23507)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.054520490071821 | 180 | Clue absent 107/180, present 142/263; direction -1. |
| Evaluation rate difference | fail | 0.0015924975670176 | 178 | Clue absent 104/178, present 148/254; direction -1. |
| Matched evaluation difference | fail | 0.057506699599815 | 432 | Matched 432/432 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0040254799610723 | 178 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 107/180, present 142/263; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0040254799610723. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23507. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23506

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23504](#phase-23504) · [Earlier phase 20506](../../question_series/browse/water_erasure.md#phase-20506) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0023304019272316 | 14 | Ordinary brier. N=137, baseline 0.1800023321, candidate 0.182332734. |
| Ordinary midpoint, log loss | fail | -0.0056059642200491 | 14 | Ordinary log. N=137, baseline 0.5421045243, candidate 0.5477104885. |
| Sphere midpoint, Brier loss | fail | -0.0026020439301964 | 14 | Sphere brier. N=137, baseline 0.1784646464, candidate 0.1810666903. |
| Sphere midpoint, log loss | fail | -0.0063301440633976 | 14 | Sphere log. N=137, baseline 0.5378799436, candidate 0.5442100877. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=137, baseline 0.1800023321, candidate 0.182332734. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=137, baseline 0.5378799436, candidate 0.5442100877. Score -0.0063301440633976. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23507

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23505](#phase-23505) · [Earlier phase 20507](../../question_series/browse/water_overlap.md#phase-20507) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00083141050149993 | 93 | Ordinary brier. N=432, baseline 0.2436669097, candidate 0.2428354992. |
| Ordinary midpoint, log loss | pass | 0.0016888958502373 | 93 | Ordinary log. N=432, baseline 0.6804353749, candidate 0.6787464791. |
| Sphere midpoint, Brier loss | pass | 0.00083206345297374 | 93 | Sphere brier. N=432, baseline 0.2436662243, candidate 0.2428341609. |
| Sphere midpoint, log loss | pass | 0.0016902180395438 | 93 | Sphere log. N=432, baseline 0.6804339838, candidate 0.6787437657. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=432, baseline 0.2436669097, candidate 0.2428354992. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [six or more waters in the full shell]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=432, baseline 0.6804339838, candidate 0.6787437657. Score 0.0016902180395438. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23508

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20508](../../question_series/browse/water_enrichment.md#phase-20508) · [Earlier phase 20508](../../question_series/browse/water_enrichment.md#phase-20508) (four_pass) · Follow [23509](#phase-23509) / [23510](#phase-23510)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.0076588314731011 | 37 | Cross-fitted calibration. N=556, baseline 0.2432845058, candidate 0.2356256743. |
| Evaluation Brier loss | pass | 0.0089276385382746 | 55 | Evaluation. N=569, baseline 0.2457337855, candidate 0.2368061469. |
| Evaluation squared angular loss | pass | 0.020080680300968 | 55 | Evaluation angular loss. N=569, baseline 0.6059023784, candidate 0.5858216981. |
| Weakest evaluation block, Brier loss | pass | 0.004016741044771 | 55 | Four block gains 0.0241466, 0.005248789, 0.007398165, 0.004016741. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2432845058, candidate 0.2356256743. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two current cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.0241466, 0.005248789, 0.007398165, 0.004016741. Score 0.004016741044771. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23509 and 23510. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23509

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23508](#phase-23508) · [Earlier phase 20509](../../question_series/browse/water_compression.md#phase-20509) (four_fail) · Follow [23511](#phase-23511)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.17962382445141 | 55 | Clue absent 29/55, present 41/58; direction +1. |
| Evaluation rate difference | fail | 0.097014925373134 | 67 | Clue absent 35/70, present 40/67; direction +1. |
| Matched evaluation difference | fail | 0.075031928480204 | 137 | Matched 137/137 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.082089552238806 | 67 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 29/55, present 41/58; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.082089552238806. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23511. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 23510

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23508](#phase-23508) · [Earlier phase 20510](../../question_series/browse/water_sphere.md#phase-20510) (four_pass) · Follow [23512](#phase-23512)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.21330798479087 | 180 | Clue absent 54/180, present 135/263; direction +1. |
| Evaluation rate difference | pass | 0.21573918428736 | 178 | Clue absent 52/178, present 129/254; direction +1. |
| Matched evaluation difference | pass | 0.19788139657785 | 432 | Matched 432/432 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.21012120675927 | 178 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 54/180, present 135/263; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two current cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.21012120675927. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23512. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23511

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23509](#phase-23509) · [Earlier phase 20511](../../question_series/browse/water_erasure.md#phase-20511) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0020305713566511 | 14 | Ordinary brier. N=137, baseline 0.2500867478, candidate 0.2521173191. |
| Ordinary midpoint, log loss | fail | -0.0042188137892926 | 14 | Ordinary log. N=137, baseline 0.6936628368, candidate 0.6978816506. |
| Sphere midpoint, Brier loss | fail | -0.0020043303191168 | 14 | Sphere brier. N=137, baseline 0.2501510394, candidate 0.2521553697. |
| Sphere midpoint, log loss | fail | -0.0041624775905486 | 14 | Sphere log. N=137, baseline 0.693801941, candidate 0.6979644186. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=137, baseline 0.2500867478, candidate 0.2521173191. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=137, baseline 0.693801941, candidate 0.6979644186. Score -0.0041624775905486. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23512

Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23510](#phase-23510) · [Earlier phase 20512](../../question_series/browse/water_overlap.md#phase-20512) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0011017522525195 | 36 | Ordinary brier. N=432, baseline 0.2351276038, candidate 0.2362293561. |
| Ordinary midpoint, log loss | fail | -0.0021865800295028 | 36 | Ordinary log. N=432, baseline 0.6627948982, candidate 0.6649814782. |
| Sphere midpoint, Brier loss | fail | -0.0010871982934701 | 36 | Sphere brier. N=432, baseline 0.2350635304, candidate 0.2361507286. |
| Sphere midpoint, log loss | fail | -0.0021547910488623 | 36 | Sphere log. N=432, baseline 0.6626556327, candidate 0.6648104238. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=432, baseline 0.2351276038, candidate 0.2362293561. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two current cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=432, baseline 0.6626556327, candidate 0.6648104238. Score -0.0021547910488623. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23513

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20513](../../question_series/browse/water_enrichment.md#phase-20513) · [Earlier phase 20513](../../question_series/browse/water_enrichment.md#phase-20513) (four_pass) · Follow [23514](#phase-23514) / [23515](#phase-23515)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.019358333376614 | 66 | Cross-fitted calibration. N=556, baseline 0.2465703913, candidate 0.2272120579. |
| Evaluation Brier loss | pass | 0.025504950615728 | 96 | Evaluation. N=569, baseline 0.2387242543, candidate 0.2132193037. |
| Evaluation squared angular loss | pass | 0.059448756498222 | 96 | Evaluation angular loss. N=569, baseline 0.5956151632, candidate 0.5361664067. |
| Weakest evaluation block, Brier loss | pass | 0.013099907839578 | 96 | Four block gains 0.03989493, 0.03467771, 0.01785115, 0.01309991. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.2465703913, candidate 0.2272120579. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 0.03989493, 0.03467771, 0.01785115, 0.01309991. Score 0.013099907839578. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23514 and 23515. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23514

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23513](#phase-23513) · [Earlier phase 20514](../../question_series/browse/water_compression.md#phase-20514) (incomplete) · Follow [23516](#phase-23516)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.44319968553459 | 96 | Clue absent 67/159, present 83/96; direction +1. |
| Evaluation rate difference | pass | 0.45878220140515 | 122 | Clue absent 62/140, present 110/122; direction +1. |
| Matched evaluation difference | pass | 0.46006264692705 | 262 | Matched 262/262 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.45058548009368 | 122 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 67/159, present 83/96; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.45058548009368. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23516. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23515

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23513](#phase-23513) · [Earlier phase 20515](../../question_series/browse/water_sphere.md#phase-20515) (mixed) · Follow [23517](#phase-23517)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.047932330827068 | 133 | Clue absent 99/168, present 72/133; direction -1. |
| Evaluation rate difference | fail | -0.00069138363149252 | 133 | Clue absent 98/174, present 75/133; direction -1. |
| Matched evaluation difference | fail | -0.0049414600611945 | 307 | Matched 307/307 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0082101806239737 | 133 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 99/168, present 72/133; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0082101806239737. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23517. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23516

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23514](#phase-23514) · [Earlier phase 20516](../../question_series/browse/water_erasure.md#phase-20516) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0042927432527011 | 31 | Ordinary brier. N=262, baseline 0.1898299505, candidate 0.1941226937. |
| Ordinary midpoint, log loss | fail | -0.0089770703050592 | 31 | Ordinary log. N=262, baseline 0.565416212, candidate 0.5743932823. |
| Sphere midpoint, Brier loss | fail | -0.0043121071271005 | 31 | Sphere brier. N=262, baseline 0.1879834308, candidate 0.1922955379. |
| Sphere midpoint, log loss | fail | -0.0085262398853609 | 31 | Sphere log. N=262, baseline 0.5607280308, candidate 0.5692542706. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=262, baseline 0.1898299505, candidate 0.1941226937. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=262, baseline 0.5607280308, candidate 0.5692542706. Score -0.0085262398853609. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23517

Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23515](#phase-23515) · [Earlier phase 20517](../../question_series/browse/water_overlap.md#phase-20517) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -7.738351058062e-05 | 94 | Ordinary brier. N=307, baseline 0.246133263, candidate 0.2462106465. |
| Ordinary midpoint, log loss | fail | -0.00015704364956182 | 94 | Ordinary log. N=307, baseline 0.68539859, candidate 0.6855556337. |
| Sphere midpoint, Brier loss | fail | -7.720483829049e-05 | 94 | Sphere brier. N=307, baseline 0.2461334004, candidate 0.2462106052. |
| Sphere midpoint, log loss | fail | -0.00015667371249761 | 94 | Sphere log. N=307, baseline 0.685398876, candidate 0.6855555497. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · replacement of at least one water beyond net count change · both [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=307, baseline 0.246133263, candidate 0.2462106465. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=307, baseline 0.685398876, candidate 0.6855555497. Score -0.00015667371249761. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 23518

Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 20518](../../question_series/browse/water_enrichment.md#phase-20518) · [Earlier phase 20518](../../question_series/browse/water_enrichment.md#phase-20518) (four_pass) · Follow [23519](#phase-23519) / [23520](#phase-23520)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.015659964913665 | 66 | Cross-fitted calibration. N=556, baseline 0.244308758, candidate 0.2286487931. |
| Evaluation Brier loss | pass | 0.011262552138928 | 96 | Evaluation. N=569, baseline 0.2396477797, candidate 0.2283852276. |
| Evaluation squared angular loss | pass | 0.028507322250381 | 96 | Evaluation angular loss. N=569, baseline 0.596831842, candidate 0.5683245198. |
| Weakest evaluation block, Brier loss | fail | -0.00088609373117038 | 96 | Four block gains -0.0008860937, 0.02353807, 0.005823007, 0.01082692. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [six or more waters in the full shell]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=556, baseline 0.244308758, candidate 0.2286487931. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [at least two earlier cone waters]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0008860937, 0.02353807, 0.005823007, 0.01082692. Score -0.00088609373117038. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 23519 and 23520. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 23519

Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23518](#phase-23518) · [Earlier phase 20519](../../question_series/browse/water_compression.md#phase-20519) (incomplete) · Follow [23521](#phase-23521)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.21167452830189 | 96 | Clue absent 74/159, present 65/96; direction +1. |
| Evaluation rate difference | pass | 0.24461358313817 | 122 | Clue absent 61/140, present 83/122; direction +1. |
| Matched evaluation difference | pass | 0.25076150372761 | 262 | Matched 262/262 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.2364168618267 | 122 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 74/159, present 65/96; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.2364168618267. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23521. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23520

Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 23518](#phase-23518) · [Earlier phase 20520](../../question_series/browse/water_sphere.md#phase-20520) (four_pass) · Follow [23522](#phase-23522)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.29605263157895 | 133 | Clue absent 45/168, present 75/133; direction +1. |
| Evaluation rate difference | pass | 0.20534093855328 | 133 | Clue absent 48/174, present 64/133; direction +1. |
| Matched evaluation difference | pass | 0.20186477074027 | 307 | Matched 307/307 evaluation cases on the two remaining clues. |
| Worst single label flip | pass | 0.1978221415608 | 133 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Calibration rate difference. Clue absent 45/168, present 75/133; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [at least two earlier cone waters], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Pass. Smallest directional difference after one feasible evaluation label flip. Score 0.1978221415608. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. Follow 23522. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23521

Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23519](#phase-23519) · [Earlier phase 20521](../../question_series/browse/water_erasure.md#phase-20521) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00092470520165269 | 31 | Ordinary brier. N=262, baseline 0.2375323478, candidate 0.2366076426. |
| Ordinary midpoint, log loss | pass | 0.0020302792164708 | 31 | Ordinary log. N=262, baseline 0.6678791372, candidate 0.665848858. |
| Sphere midpoint, Brier loss | pass | 0.00099204459463445 | 31 | Sphere brier. N=262, baseline 0.2374688325, candidate 0.2364767879. |
| Sphere midpoint, log loss | pass | 0.0021785968793884 | 31 | Sphere log. N=262, baseline 0.6677454458, candidate 0.6655668489. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=262, baseline 0.2375323478, candidate 0.2366076426. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=262, baseline 0.6677454458, candidate 0.6655668489. Score 0.0021785968793884. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 23522

Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 23520](#phase-23520) · [Earlier phase 20522](../../question_series/browse/water_overlap.md#phase-20522) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0028074231066907 | 45 | Ordinary brier. N=307, baseline 0.2232969233, candidate 0.2261043464. |
| Ordinary midpoint, log loss | fail | -0.006061952257558 | 45 | Ordinary log. N=307, baseline 0.6382805319, candidate 0.6443424841. |
| Sphere midpoint, Brier loss | fail | -0.0029069331833903 | 45 | Sphere brier. N=307, baseline 0.2231929887, candidate 0.2260999219. |
| Sphere midpoint, log loss | fail | -0.0062862834817186 | 45 | Sphere log. N=307, baseline 0.6380466692, candidate 0.6443329527. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Identified water oxygens near a named sodium–chloride pair in the original simulation. |
| **What** | What specific proposition does this phase test? | Water exchange around an ion pair · retention of at least one original water · both [at least two current cone waters] and [six or more waters in the full shell]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The tracked water cones. Source `results/ion_shape/cases.tsv.gz`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=307, baseline 0.2232969233, candidate 0.2261043464. |
| **When** | When were the measurements or evaluation partitions defined? | 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [positive mean water projection toward the chloride]. Third clue [at least two earlier cone waters]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=307, baseline 0.6380466692, candidate 0.6443329527. Score -0.0062862834817186. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).
