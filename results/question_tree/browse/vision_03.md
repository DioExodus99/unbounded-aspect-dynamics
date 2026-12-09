# First-person visual reports · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24173

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [the second target orientation code]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21173](../../question_series/browse/vision_enrichment.md#phase-21173) · [Earlier phase 21173](../../question_series/browse/vision_enrichment.md#phase-21173) (mixed) · Follow [24174](#phase-24174) / [24175](#phase-24175)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00010265302512785 | 339 | Cross-fitted calibration. N=4037, baseline 0.25014276, candidate 0.2500401069. |
| Evaluation Brier loss | pass | 0.00016069377672134 | 499 | Evaluation. N=3561, baseline 0.250023057, candidate 0.2498623632. |
| Evaluation squared angular loss | pass | 0.0004436437785772 | 499 | Evaluation angular loss. N=3561, baseline 0.6168106065, candidate 0.6163669627. |
| Weakest evaluation block, Brier loss | fail | -0.00030160179341068 | 499 | Four block gains 0.0003240806, -0.0003016018, 0.0002699139, 0.0002352939. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [the second target orientation code]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.25014276, candidate 0.2500401069. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a cue-side switch from the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0003240806, -0.0003016018, 0.0002699139, 0.0002352939. Score -0.00030160179341068. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24174 and 24175. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24174

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24173](#phase-24173) · [Earlier phase 21174](../../question_series/browse/vision_compression.md#phase-21174) (mixed) · Follow [24176](#phase-24176)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.036327365782712 | 1494 | Clue absent 703/1494, present 774/1527; direction +1. |
| Evaluation rate difference | fail | 0.032518757273999 | 1337 | Clue absent 639/1338, present 682/1337; direction +1. |
| Matched evaluation difference | fail | 0.032368026782376 | 2675 | Matched 2675/2675 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.031770814117679 | 1337 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 703/1494, present 774/1527; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.031770814117679. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24176. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24175

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24173](#phase-24173) · [Earlier phase 21175](../../question_series/browse/vision_sphere.md#phase-21175) (mixed) · Follow [24177](#phase-24177)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.03589771419047 | 499 | Clue absent 261/517, present 234/499; direction -1. |
| Evaluation rate difference | fail | 0.011245463072468 | 434 | Clue absent 219/434, present 223/452; direction -1. |
| Matched evaluation difference | fail | 0.011827989320604 | 886 | Matched 886/886 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0089413156070307 | 434 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 261/517, present 234/499; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0089413156070307. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24177. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24176

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24174](#phase-24174) · [Earlier phase 21176](../../question_series/browse/vision_erasure.md#phase-21176) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0002927895042045 | 293 | Ordinary brier. N=2675, baseline 0.2497743677, candidate 0.2500671572. |
| Ordinary midpoint, log loss | fail | -0.00058612341428743 | 293 | Ordinary log. N=2675, baseline 0.6926957559, candidate 0.6932818793. |
| Sphere midpoint, Brier loss | fail | -0.00029294510492928 | 293 | Sphere brier. N=2675, baseline 0.2497743645, candidate 0.2500673096. |
| Sphere midpoint, log loss | fail | -0.00058643575489059 | 293 | Sphere log. N=2675, baseline 0.6926957494, candidate 0.6932821851. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2675, baseline 0.2497743677, candidate 0.2500671572. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2675, baseline 0.6926957494, candidate 0.6932821851. Score -0.00058643575489059. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24177

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24175](#phase-24175) · [Earlier phase 21177](../../question_series/browse/vision_overlap.md#phase-21177) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00012640349056731 | 98 | Ordinary brier. N=886, baseline 0.2501219479, candidate 0.2499955444. |
| Ordinary midpoint, log loss | pass | 0.00025333868079069 | 98 | Ordinary log. N=886, baseline 0.6933913572, candidate 0.6931380185. |
| Sphere midpoint, Brier loss | pass | 0.00012652146801606 | 98 | Sphere brier. N=886, baseline 0.2501220097, candidate 0.2499954883. |
| Sphere midpoint, log loss | pass | 0.00025357517929725 | 98 | Sphere log. N=886, baseline 0.6933914811, candidate 0.6931379059. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=886, baseline 0.2501219479, candidate 0.2499955444. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=886, baseline 0.6933914811, candidate 0.6931379059. Score 0.00025357517929725. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24178

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [the second target orientation code]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21178](../../question_series/browse/vision_enrichment.md#phase-21178) · [Earlier phase 21178](../../question_series/browse/vision_enrichment.md#phase-21178) (mixed) · Follow [24179](#phase-24179) / [24180](#phase-24180)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -9.8311704303605e-05 | 339 | Cross-fitted calibration. N=4037, baseline 0.2480675672, candidate 0.2481658789. |
| Evaluation Brier loss | pass | 0.00017172710106328 | 499 | Evaluation. N=3561, baseline 0.2495328431, candidate 0.249361116. |
| Evaluation squared angular loss | pass | 0.00032185319081091 | 499 | Evaluation angular loss. N=3561, baseline 0.6148850629, candidate 0.6145632097. |
| Weakest evaluation block, Brier loss | fail | -0.00028314345313007 | 499 | Four block gains -0.0002831435, 0.0003450255, 0.0006434298, -1.096067e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [the second target orientation code]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2480675672, candidate 0.2481658789. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a cue-side switch from the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0002831435, 0.0003450255, 0.0006434298, -1.096067e-05. Score -0.00028314345313007. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24179 and 24180. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 24179

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24178](#phase-24178) · [Earlier phase 21179](../../question_series/browse/vision_compression.md#phase-21179) (mixed) · Follow [24181](#phase-24181)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.020519537218948 | 1494 | Clue absent 664/1494, present 710/1527; direction +1. |
| Evaluation rate difference | fail | 0.031749572084838 | 1337 | Clue absent 601/1338, present 643/1337; direction +1. |
| Matched evaluation difference | fail | 0.031097235792333 | 2675 | Matched 2675/2675 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.031001628928518 | 1337 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 664/1494, present 710/1527; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.031001628928518. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24181. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24180

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24178](#phase-24178) · [Earlier phase 21180](../../question_series/browse/vision_sphere.md#phase-21180) (mixed) · Follow [24182](#phase-24182)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0057174309935151 | 499 | Clue absent 234/517, present 223/499; direction -1. |
| Evaluation rate difference | fail | 0.01539496757881 | 434 | Clue absent 216/434, present 218/452; direction -1. |
| Matched evaluation difference | fail | 0.014251823587924 | 886 | Matched 886/886 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.013090820113372 | 434 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 234/517, present 223/499; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.013090820113372. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24182. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24181

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24179](#phase-24179) · [Earlier phase 21181](../../question_series/browse/vision_erasure.md#phase-21181) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00020814951215786 | 293 | Ordinary brier. N=2675, baseline 0.2487471781, candidate 0.2489553276. |
| Ordinary midpoint, log loss | fail | -0.00041992793406431 | 293 | Ordinary log. N=2675, baseline 0.6906389696, candidate 0.6910588976. |
| Sphere midpoint, Brier loss | fail | -0.00020822654615543 | 293 | Sphere brier. N=2675, baseline 0.2487472205, candidate 0.248955447. |
| Sphere midpoint, log loss | fail | -0.00042008445826824 | 293 | Sphere log. N=2675, baseline 0.690639055, candidate 0.6910591395. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2675, baseline 0.2487471781, candidate 0.2489553276. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2675, baseline 0.690639055, candidate 0.6910591395. Score -0.00042008445826824. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24182

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24180](#phase-24180) · [Earlier phase 21182](../../question_series/browse/vision_overlap.md#phase-21182) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -6.8527243416217e-05 | 98 | Ordinary brier. N=886, baseline 0.2514784294, candidate 0.2515469566. |
| Ordinary midpoint, log loss | fail | -0.00013836822045676 | 98 | Ordinary log. N=886, baseline 0.6961223428, candidate 0.696260711. |
| Sphere midpoint, Brier loss | fail | -6.8507517101468e-05 | 98 | Sphere brier. N=886, baseline 0.2514784458, candidate 0.2515469533. |
| Sphere midpoint, log loss | fail | -0.00013832839000716 | 98 | Sphere log. N=886, baseline 0.696122376, candidate 0.6962607043. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [the second target orientation code]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=886, baseline 0.2514784294, candidate 0.2515469566. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=886, baseline 0.696122376, candidate 0.6962607043. Score -0.00013832839000716. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24183

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21183](../../question_series/browse/vision_enrichment.md#phase-21183) · [Earlier phase 21183](../../question_series/browse/vision_enrichment.md#phase-21183) (four_pass) · Follow [24184](#phase-24184) / [24185](#phase-24185)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00053623805427708 | 299 | Cross-fitted calibration. N=4037, baseline 0.250163124, candidate 0.2496268859. |
| Evaluation Brier loss | fail | -2.9452408580377e-05 | 474 | Evaluation. N=3561, baseline 0.2500395729, candidate 0.2500690253. |
| Evaluation squared angular loss | pass | 0.00037501055437561 | 474 | Evaluation angular loss. N=3561, baseline 0.6166134803, candidate 0.6162384698. |
| Weakest evaluation block, Brier loss | fail | -0.0011309471625764 | 474 | Four block gains -0.001130947, -0.0007373198, -0.0004377385, 0.002958915. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.250163124, candidate 0.2496268859. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001130947, -0.0007373198, -0.0004377385, 0.002958915. Score -0.0011309471625764. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24184 and 24185. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 24184

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24183](#phase-24183) · [Earlier phase 21184](../../question_series/browse/vision_compression.md#phase-21184) (mixed) · Follow [24186](#phase-24186)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.06270710508512 | 1504 | Clue absent 798/1504, present 721/1541; direction -1. |
| Evaluation rate difference | fail | 0.032329791922378 | 1281 | Clue absent 665/1286, present 621/1281; direction -1. |
| Matched evaluation difference | fail | 0.031462898465931 | 2567 | Matched 2567/2567 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.031549151797475 | 1281 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 798/1504, present 721/1541; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.031549151797475. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24186. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24185

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24183](#phase-24183) · [Earlier phase 21185](../../question_series/browse/vision_sphere.md#phase-21185) (mixed) · Follow [24187](#phase-24187)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.017993581284721 | 474 | Clue absent 241/518, present 212/474; direction -1. |
| Evaluation rate difference | fail | -0.010222465132285 | 495 | Clue absent 235/495, present 242/499; direction -1. |
| Matched evaluation difference | fail | -0.0092972439372719 | 994 | Matched 994/994 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.012242667152487 | 495 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 241/518, present 212/474; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.012242667152487. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24187. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24186

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24184](#phase-24184) · [Earlier phase 21186](../../question_series/browse/vision_erasure.md#phase-21186) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00036151604883453 | 306 | Ordinary brier. N=2567, baseline 0.2497416147, candidate 0.2501031307. |
| Ordinary midpoint, log loss | fail | -0.00072330644960172 | 306 | Ordinary log. N=2567, baseline 0.6926303246, candidate 0.693353631. |
| Sphere midpoint, Brier loss | fail | -0.00036167891887207 | 306 | Sphere brier. N=2567, baseline 0.2497416081, candidate 0.250103287. |
| Sphere midpoint, log loss | fail | -0.00072363288089117 | 306 | Sphere log. N=2567, baseline 0.6926303114, candidate 0.6933539443. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2567, baseline 0.2497416147, candidate 0.2501031307. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2567, baseline 0.6926303114, candidate 0.6933539443. Score -0.00072363288089117. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24187

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24185](#phase-24185) · [Earlier phase 21187](../../question_series/browse/vision_overlap.md#phase-21187) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00011588431217618 | 85 | Ordinary brier. N=994, baseline 0.2502076625, candidate 0.2500917782. |
| Ordinary midpoint, log loss | pass | 0.00023389074311686 | 85 | Ordinary log. N=994, baseline 0.6935693686, candidate 0.6933354779. |
| Sphere midpoint, Brier loss | pass | 0.00011598003395485 | 85 | Sphere brier. N=994, baseline 0.2502077522, candidate 0.2500917721. |
| Sphere midpoint, log loss | pass | 0.00023408384104062 | 85 | Sphere log. N=994, baseline 0.6935695494, candidate 0.6933354656. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=994, baseline 0.2502076625, candidate 0.2500917782. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=994, baseline 0.6935695494, candidate 0.6933354656. Score 0.00023408384104062. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24188

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21188](../../question_series/browse/vision_enrichment.md#phase-21188) · [Earlier phase 21188](../../question_series/browse/vision_enrichment.md#phase-21188) (mixed) · Follow [24189](#phase-24189) / [24190](#phase-24190)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -1.3404916694576e-05 | 315 | Cross-fitted calibration. N=4037, baseline 0.2480150016, candidate 0.2480284065. |
| Evaluation Brier loss | fail | -3.4283341691949e-05 | 491 | Evaluation. N=3561, baseline 0.2495591184, candidate 0.2495934018. |
| Evaluation squared angular loss | fail | -9.84145179872e-06 | 491 | Evaluation angular loss. N=3561, baseline 0.6148638533, candidate 0.6148736947. |
| Weakest evaluation block, Brier loss | fail | -0.00047273856692817 | 491 | Four block gains -0.0004619304, 0.0004419999, 0.000369035, -0.0004727386. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2480150016, candidate 0.2480284065. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a cue-side switch from the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0004619304, 0.0004419999, 0.000369035, -0.0004727386. Score -0.00047273856692817. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24189 and 24190. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24189

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24188](#phase-24188) · [Earlier phase 21189](../../question_series/browse/vision_compression.md#phase-21189) (mixed) · Follow [24191](#phase-24191)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.021384041245119 | 1510 | Clue absent 675/1510, present 719/1535; direction +1. |
| Evaluation rate difference | fail | 0.012994307059344 | 1263 | Clue absent 587/1263, present 623/1304; direction +1. |
| Matched evaluation difference | fail | 0.012937331587704 | 2567 | Matched 2567/2567 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.012202541421972 | 1263 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 675/1510, present 719/1535; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.012202541421972. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24191. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24190

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24188](#phase-24188) · [Earlier phase 21190](../../question_series/browse/vision_sphere.md#phase-21190) (mixed) · Follow [24192](#phase-24192)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0092645665898346 | 491 | Clue absent 223/501, present 214/491; direction -1. |
| Evaluation rate difference | fail | -0.038855244769408 | 485 | Clue absent 230/509, present 238/485; direction -1. |
| Matched evaluation difference | fail | -0.040679382569226 | 994 | Matched 994/994 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.040917100439511 | 485 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 223/501, present 214/491; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.040917100439511. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24192. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24191

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24189](#phase-24189) · [Earlier phase 21191](../../question_series/browse/vision_erasure.md#phase-21191) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -7.917077414149e-05 | 1504 | Ordinary brier. N=2567, baseline 0.2493216987, candidate 0.2494008694. |
| Ordinary midpoint, log loss | fail | -0.0001592735490128 | 1504 | Ordinary log. N=2567, baseline 0.6917914498, candidate 0.6919507234. |
| Sphere midpoint, Brier loss | fail | -7.9120822503886e-05 | 1504 | Sphere brier. N=2567, baseline 0.2493217635, candidate 0.2494008843. |
| Sphere midpoint, log loss | fail | -0.00015917292057721 | 1504 | Sphere log. N=2567, baseline 0.6917915803, candidate 0.6919507533. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2567, baseline 0.2493216987, candidate 0.2494008694. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the second target orientation code]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2567, baseline 0.6917915803, candidate 0.6919507533. Score -0.00015917292057721. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24192

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24190](#phase-24190) · [Earlier phase 21192](../../question_series/browse/vision_overlap.md#phase-21192) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 7.4597424335854e-05 | 85 | Ordinary brier. N=994, baseline 0.2501546283, candidate 0.2500800309. |
| Ordinary midpoint, log loss | pass | 0.00015148587558211 | 85 | Ordinary log. N=994, baseline 0.6934766192, candidate 0.6933251334. |
| Sphere midpoint, Brier loss | pass | 7.46364308708e-05 | 85 | Sphere brier. N=994, baseline 0.2501546681, candidate 0.2500800316. |
| Sphere midpoint, log loss | pass | 0.00015156507184155 | 85 | Sphere log. N=994, baseline 0.6934767, candidate 0.6933251349. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=994, baseline 0.2501546283, candidate 0.2500800309. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=994, baseline 0.6934767, candidate 0.6933251349. Score 0.00015156507184155. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24193

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21193](../../question_series/browse/vision_enrichment.md#phase-21193) · [Earlier phase 21193](../../question_series/browse/vision_enrichment.md#phase-21193) (four_pass) · Follow [24194](#phase-24194) / [24195](#phase-24195)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00042093041534083 | 339 | Cross-fitted calibration. N=4037, baseline 0.2501668679, candidate 0.2497459375. |
| Evaluation Brier loss | fail | -0.0001398146163657 | 478 | Evaluation. N=3561, baseline 0.2500158754, candidate 0.25015569. |
| Evaluation squared angular loss | pass | 0.00015400574613711 | 478 | Evaluation angular loss. N=3561, baseline 0.616796082, candidate 0.6166420763. |
| Weakest evaluation block, Brier loss | fail | -0.0014606187714995 | 478 | Four block gains -0.001460619, -0.0009468582, -0.0005109509, 0.003227526. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2501668679, candidate 0.2497459375. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001460619, -0.0009468582, -0.0005109509, 0.003227526. Score -0.0014606187714995. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24194 and 24195. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 24194

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24193](#phase-24193) · [Earlier phase 21194](../../question_series/browse/vision_compression.md#phase-21194) (mixed) · Follow [24196](#phase-24196)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.053703443520514 | 1505 | Clue absent 778/1505, present 712/1537; direction -1. |
| Evaluation rate difference | fail | 0.018855703977285 | 1317 | Clue absent 681/1347, present 641/1317; direction -1. |
| Matched evaluation difference | fail | 0.019795143388647 | 2664 | Matched 2664/2664 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.018096402534612 | 1317 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 778/1505, present 712/1537; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.018096402534612. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24196. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24195

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24193](#phase-24193) · [Earlier phase 21195](../../question_series/browse/vision_sphere.md#phase-21195) (mixed) · Follow [24197](#phase-24197)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.042492493707663 | 478 | Clue absent 261/517, present 221/478; direction -1. |
| Evaluation rate difference | fail | 0.025126653462193 | 434 | Clue absent 219/434, present 222/463; direction -1. |
| Matched evaluation difference | fail | 0.020402872399754 | 897 | Matched 897/897 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.022822505996755 | 434 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 261/517, present 221/478; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.022822505996755. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24197. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24196

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24194](#phase-24194) · [Earlier phase 21196](../../question_series/browse/vision_erasure.md#phase-21196) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00020339457225363 | 293 | Ordinary brier. N=2664, baseline 0.2499506446, candidate 0.2501540392. |
| Ordinary midpoint, log loss | fail | -0.00040758199702784 | 293 | Ordinary log. N=2664, baseline 0.6930486164, candidate 0.6934561984. |
| Sphere midpoint, Brier loss | fail | -0.00020381435863198 | 293 | Sphere brier. N=2664, baseline 0.2499507253, candidate 0.2501545396. |
| Sphere midpoint, log loss | fail | -0.00040842709805866 | 293 | Sphere log. N=2664, baseline 0.6930487781, candidate 0.6934572052. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2664, baseline 0.2499506446, candidate 0.2501540392. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2664, baseline 0.6930487781, candidate 0.6934572052. Score -0.00040842709805866. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24197

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24195](#phase-24195) · [Earlier phase 21197](../../question_series/browse/vision_overlap.md#phase-21197) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00027971802349555 | 98 | Ordinary brier. N=897, baseline 0.2498394773, candidate 0.2501191953. |
| Ordinary midpoint, log loss | fail | -0.0005596741529883 | 98 | Ordinary log. N=897, baseline 0.6928261082, candidate 0.6933857824. |
| Sphere midpoint, Brier loss | fail | -0.00027965993134541 | 98 | Sphere brier. N=897, baseline 0.2498395284, candidate 0.2501191884. |
| Sphere midpoint, log loss | fail | -0.00055955774062688 | 98 | Sphere log. N=897, baseline 0.6928262108, candidate 0.6933857685. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=897, baseline 0.2498394773, candidate 0.2501191953. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=897, baseline 0.6928262108, candidate 0.6933857685. Score -0.00055955774062688. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24198

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21198](../../question_series/browse/vision_enrichment.md#phase-21198) · [Earlier phase 21198](../../question_series/browse/vision_enrichment.md#phase-21198) (four_pass) · Follow [24199](#phase-24199) / [24200](#phase-24200)

**Conclusion** · Supported — Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00010121708090993 | 67 | Cross-fitted calibration. N=4037, baseline 0.2479356226, candidate 0.2480368397. |
| Evaluation Brier loss | fail | -5.4285445180019e-05 | 98 | Evaluation. N=3561, baseline 0.24944763, candidate 0.2495019154. |
| Evaluation squared angular loss | pass | 3.6194352018848e-06 | 98 | Evaluation angular loss. N=3561, baseline 0.6147363327, candidate 0.6147327133. |
| Weakest evaluation block, Brier loss | fail | -0.00056615518101411 | 98 | Four block gains 0.0002935787, 2.254314e-06, -0.0005661552, 0.0001095172. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2479356226, candidate 0.2480368397. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a target present on the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0002935787, 2.254314e-06, -0.0005661552, 0.0001095172. Score -0.00056615518101411. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24199 and 24200. |

Ordinary decision code 3. Equivalent UAD sphere point (0, 0.65753424657534, -0.75342465753425).

## Phase 24199

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24198](#phase-24198) · [Earlier phase 21199](../../question_series/browse/vision_compression.md#phase-21199) (mixed) · Follow [24201](#phase-24201)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.036595373806423 | 293 | Clue absent 124/293, present 1264/2749; direction +1. |
| Evaluation rate difference | fail | 0.0025875421107542 | 273 | Clue absent 129/273, present 1136/2391; direction +1. |
| Matched evaluation difference | fail | 0.0034079414960858 | 2664 | Matched 2664/2664 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0010754615522495 | 273 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 124/293, present 1264/2749; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0010754615522495. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24201. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24200

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24198](#phase-24198) · [Earlier phase 21200](../../question_series/browse/vision_sphere.md#phase-21200) (mixed) · Follow [24202](#phase-24202)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.049439173662776 | 98 | Clue absent 48/98, present 395/897; direction -1. |
| Evaluation rate difference | fail | 0.037698854155078 | 89 | Clue absent 44/89, present 369/808; direction -1. |
| Matched evaluation difference | fail | 0.048207381091166 | 897 | Matched 897/897 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.026462899098899 | 89 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 48/98, present 395/897; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.026462899098899. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24202. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24201

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24199](#phase-24199) · [Earlier phase 21201](../../question_series/browse/vision_erasure.md#phase-21201) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -8.2568321643189e-05 | 293 | Ordinary brier. N=2664, baseline 0.2497372706, candidate 0.2498198389. |
| Ordinary midpoint, log loss | fail | -0.0001660403773841 | 293 | Ordinary log. N=2664, baseline 0.6926261745, candidate 0.6927922148. |
| Sphere midpoint, Brier loss | fail | -8.2411429021489e-05 | 293 | Sphere brier. N=2664, baseline 0.2497374988, candidate 0.2498199102. |
| Sphere midpoint, log loss | fail | -0.00016572130827952 | 293 | Sphere log. N=2664, baseline 0.6926266374, candidate 0.6927923587. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2664, baseline 0.2497372706, candidate 0.2498198389. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [signed target contrast above the calibration median]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2664, baseline 0.6926266374, candidate 0.6927923587. Score -0.00016572130827952. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24202

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24200](#phase-24200) · [Earlier phase 21202](../../question_series/browse/vision_overlap.md#phase-21202) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00011103571138613 | 98 | Ordinary brier. N=897, baseline 0.2485502287, candidate 0.2486612644. |
| Ordinary midpoint, log loss | fail | -0.00022338614804018 | 98 | Ordinary log. N=897, baseline 0.6902475975, candidate 0.6904709836. |
| Sphere midpoint, Brier loss | fail | -0.00011084610353074 | 98 | Sphere brier. N=897, baseline 0.2485504183, candidate 0.2486612644. |
| Sphere midpoint, log loss | fail | -0.00022300502407857 | 98 | Sphere log. N=897, baseline 0.6902479786, candidate 0.6904709836. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=897, baseline 0.2485502287, candidate 0.2486612644. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [signed target contrast above the calibration median]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=897, baseline 0.6902479786, candidate 0.6904709836. Score -0.00022300502407857. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24203

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21203](../../question_series/browse/vision_enrichment.md#phase-21203) · [Earlier phase 21203](../../question_series/browse/vision_enrichment.md#phase-21203) (four_pass) · Follow [24204](#phase-24204) / [24205](#phase-24205)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00054952631002969 | 65 | Cross-fitted calibration. N=4037, baseline 0.2500949295, candidate 0.2495454032. |
| Evaluation Brier loss | fail | -0.00012514867264576 | 93 | Evaluation. N=3561, baseline 0.2499976023, candidate 0.250122751. |
| Evaluation squared angular loss | pass | 0.00023076017212509 | 93 | Evaluation angular loss. N=3561, baseline 0.6167693384, candidate 0.6165385782. |
| Weakest evaluation block, Brier loss | fail | -0.0015771470018534 | 93 | Four block gains -0.001577147, -0.0008246219, -0.0006480668, 0.003549348. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2500949295, candidate 0.2495454032. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001577147, -0.0008246219, -0.0006480668, 0.003549348. Score -0.0015771470018534. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24204 and 24205. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 24204

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24203](#phase-24203) · [Earlier phase 21204](../../question_series/browse/vision_compression.md#phase-21204) (mixed) · Follow [24206](#phase-24206)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.055653868869269 | 1922 | Clue absent 994/1924, present 886/1922; direction -1. |
| Evaluation rate difference | fail | 0.022798349656853 | 1679 | Clue absent 867/1706, present 815/1679; direction -1. |
| Matched evaluation difference | fail | 0.022398696658206 | 3385 | Matched 3385/3385 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.022202757042202 | 1679 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 994/1924, present 886/1922; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.022202757042202. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24206. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24205

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24203](#phase-24203) · [Earlier phase 21205](../../question_series/browse/vision_sphere.md#phase-21205) (mixed) · Follow [24207](#phase-24207)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.046192670616634 | 93 | Clue absent 45/98, present 47/93; direction +1. |
| Evaluation rate difference | fail | 0.035247524752475 | 75 | Clue absent 33/75, present 48/101; direction +1. |
| Matched evaluation difference | fail | 0.061822815371202 | 176 | Matched 176/176 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.021914191419142 | 75 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 45/98, present 47/93; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.021914191419142. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24207. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24206

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24204](#phase-24204) · [Earlier phase 21206](../../question_series/browse/vision_erasure.md#phase-21206) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -3.6863457252317e-05 | 1913 | Ordinary brier. N=3385, baseline 0.2499302586, candidate 0.249967122. |
| Ordinary midpoint, log loss | fail | -7.3538487015523e-05 | 1913 | Ordinary log. N=3385, baseline 0.6930078743, candidate 0.6930814128. |
| Sphere midpoint, Brier loss | fail | -3.6775113217785e-05 | 1913 | Sphere brier. N=3385, baseline 0.2499303543, candidate 0.2499671294. |
| Sphere midpoint, log loss | fail | -7.3361294013918e-05 | 1913 | Sphere log. N=3385, baseline 0.6930080662, candidate 0.6930814275. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3385, baseline 0.2499302586, candidate 0.249967122. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=3385, baseline 0.6930080662, candidate 0.6930814275. Score -7.3361294013918e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24207

First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24205](#phase-24205) · [Earlier phase 21207](../../question_series/browse/vision_overlap.md#phase-21207) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00069392340744862 | 93 | Ordinary brier. N=176, baseline 0.2487076344, candidate 0.2494015578. |
| Ordinary midpoint, log loss | fail | -0.0013896595699818 | 93 | Ordinary log. N=176, baseline 0.6905602519, candidate 0.6919499115. |
| Sphere midpoint, Brier loss | fail | -0.00069413582246627 | 93 | Sphere brier. N=176, baseline 0.2487074076, candidate 0.2494015434. |
| Sphere midpoint, log loss | fail | -0.0013900862556741 | 93 | Sphere log. N=176, baseline 0.690559797, candidate 0.6919498833. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=176, baseline 0.2487076344, candidate 0.2494015578. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=176, baseline 0.690559797, candidate 0.6919498833. Score -0.0013900862556741. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24208

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21208](../../question_series/browse/vision_enrichment.md#phase-21208) · [Earlier phase 21208](../../question_series/browse/vision_enrichment.md#phase-21208) (mixed) · Follow [24209](#phase-24209) / [24210](#phase-24210)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Failed — Calibration Brier loss, grouped cross-validation. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.0001770387873346 | 66 | Cross-fitted calibration. N=4037, baseline 0.2480163696, candidate 0.2481934084. |
| Evaluation Brier loss | pass | 0.00024272524908703 | 93 | Evaluation. N=3561, baseline 0.2495264581, candidate 0.2492837328. |
| Evaluation squared angular loss | pass | 0.00043854415032241 | 93 | Evaluation angular loss. N=3561, baseline 0.6148734095, candidate 0.6144348654. |
| Weakest evaluation block, Brier loss | pass | 4.0632413010389e-05 | 93 | Four block gains 4.063241e-05, 0.0005059738, 0.000314547, 0.0001690621. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Failed — Calibration Brier loss, grouped cross-validation. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2480163696, candidate 0.2481934084. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a cue-side switch from the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Pass. Four block gains 4.063241e-05, 0.0005059738, 0.000314547, 0.0001690621. Score 4.0632413010389e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24209 and 24210. |

Ordinary decision code 13. Equivalent UAD sphere point (0.19753086419753, 0.79012345679012, -0.58024691358025).

## Phase 24209

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24208](#phase-24208) · [Earlier phase 21209](../../question_series/browse/vision_compression.md#phase-21209) (mixed) · Follow [24211](#phase-24211)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.017130592031162 | 1913 | Clue absent 850/1913, present 892/1933; direction +1. |
| Evaluation rate difference | fail | 0.026600071357105 | 1683 | Clue absent 773/1683, present 827/1702; direction +1. |
| Matched evaluation difference | fail | 0.026568391274633 | 3385 | Matched 3385/3385 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.026005894292339 | 1683 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 850/1913, present 892/1933; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.026005894292339. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24211. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24210

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24208](#phase-24208) · [Earlier phase 21210](../../question_series/browse/vision_sphere.md#phase-21210) (mixed) · Follow [24212](#phase-24212)

**Conclusion** · Supported — Evaluation rate difference, Matched evaluation difference. Failed — Calibration rate difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.048935703313583 | 93 | Clue absent 48/98, present 41/93; direction -1. |
| Evaluation rate difference | pass | 0.10357742477076 | 87 | Clue absent 44/89, present 34/87; direction -1. |
| Matched evaluation difference | pass | 0.1194417157361 | 176 | Matched 176/176 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.092083171897197 | 87 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation rate difference, Matched evaluation difference. Failed — Calibration rate difference, Worst single label flip. Calibration rate difference. Clue absent 48/98, present 41/93; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.092083171897197. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24212. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 24211

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24209](#phase-24209) · [Earlier phase 21211](../../question_series/browse/vision_erasure.md#phase-21211) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00013871407777438 | 1912 | Ordinary brier. N=3385, baseline 0.249546426, candidate 0.2496851401. |
| Ordinary midpoint, log loss | fail | -0.00027978292517805 | 1912 | Ordinary log. N=3385, baseline 0.6922430488, candidate 0.6925228318. |
| Sphere midpoint, Brier loss | fail | -0.00013868591458549 | 1912 | Sphere brier. N=3385, baseline 0.2495464915, candidate 0.2496851774. |
| Sphere midpoint, log loss | fail | -0.00027972621105299 | 1912 | Sphere log. N=3385, baseline 0.6922431809, candidate 0.6925229071. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3385, baseline 0.249546426, candidate 0.2496851401. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [signed target contrast above the calibration median]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=3385, baseline 0.6922431809, candidate 0.6925229071. Score -0.00027972621105299. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24212

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24210](#phase-24210) · [Earlier phase 21212](../../question_series/browse/vision_overlap.md#phase-21212) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0011359362709167 | 93 | Ordinary brier. N=176, baseline 0.2461880676, candidate 0.2473240038. |
| Ordinary midpoint, log loss | fail | -0.002284573512263 | 93 | Ordinary log. N=176, baseline 0.6855041714, candidate 0.6877887449. |
| Sphere midpoint, Brier loss | fail | -0.0011366779592868 | 93 | Sphere brier. N=176, baseline 0.246187288, candidate 0.247323966. |
| Sphere midpoint, log loss | fail | -0.0022860713442245 | 93 | Sphere log. N=176, baseline 0.6855025976, candidate 0.6877886689. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a rightward spatial cue] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=176, baseline 0.2461880676, candidate 0.2473240038. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the second target orientation code]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=176, baseline 0.6855025976, candidate 0.6877886689. Score -0.0022860713442245. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24213

First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21213](../../question_series/browse/vision_enrichment.md#phase-21213) · [Earlier phase 21213](../../question_series/browse/vision_enrichment.md#phase-21213) (mixed) · Follow [24214](#phase-24214) / [24215](#phase-24215)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00012908426838698 | 329 | Cross-fitted calibration. N=4037, baseline 0.2501591829, candidate 0.2500300986. |
| Evaluation Brier loss | pass | 0.00010540834219655 | 489 | Evaluation. N=3561, baseline 0.250022418, candidate 0.2499170096. |
| Evaluation squared angular loss | pass | 0.00042971059984642 | 489 | Evaluation angular loss. N=3561, baseline 0.6168098788, candidate 0.6163801682. |
| Weakest evaluation block, Brier loss | fail | -0.00063704817681248 | 489 | Four block gains 0.0004326505, -0.0006370482, 0.0003985345, -4.402025e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2501591829, candidate 0.2500300986. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a cue-side switch from the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0004326505, -0.0006370482, 0.0003985345, -4.402025e-05. Score -0.00063704817681248. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24214 and 24215. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24214

First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24213](#phase-24213) · [Earlier phase 21214](../../question_series/browse/vision_compression.md#phase-21214) (mixed) · Follow [24216](#phase-24216)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.040292509434403 | 1477 | Clue absent 691/1477, present 781/1537; direction +1. |
| Evaluation rate difference | fail | 0.033198826118855 | 1305 | Clue absent 637/1316, present 675/1305; direction +1. |
| Matched evaluation difference | fail | 0.0329358075507 | 2621 | Matched 2621/2621 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.032432542593951 | 1305 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 691/1477, present 781/1537; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.032432542593951. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24216. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24215

First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24213](#phase-24213) · [Earlier phase 21215](../../question_series/browse/vision_sphere.md#phase-21215) (mixed) · Follow [24217](#phase-24217)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.047023276119574 | 489 | Clue absent 273/534, present 227/489; direction -1. |
| Evaluation rate difference | fail | 0.0094425112367696 | 456 | Clue absent 221/456, present 230/484; direction -1. |
| Matched evaluation difference | fail | 0.0092032270635224 | 940 | Matched 940/940 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0072495287806293 | 456 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 273/534, present 227/489; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0072495287806293. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24217. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24216

First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24214](#phase-24214) · [Earlier phase 21216](../../question_series/browse/vision_erasure.md#phase-21216) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00027024358706781 | 304 | Ordinary brier. N=2621, baseline 0.2499211106, candidate 0.2501913542. |
| Ordinary midpoint, log loss | fail | -0.00054098882105835 | 304 | Ordinary log. N=2621, baseline 0.6929894146, candidate 0.6935304034. |
| Sphere midpoint, Brier loss | fail | -0.00027042556383616 | 304 | Sphere brier. N=2621, baseline 0.2499211444, candidate 0.25019157. |
| Sphere midpoint, log loss | fail | -0.00054135462082694 | 304 | Sphere log. N=2621, baseline 0.6929894824, candidate 0.6935308371. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2621, baseline 0.2499211106, candidate 0.2501913542. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2621, baseline 0.6929894824, candidate 0.6935308371. Score -0.00054135462082694. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24217

First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24215](#phase-24215) · [Earlier phase 21217](../../question_series/browse/vision_overlap.md#phase-21217) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 5.820893387104e-06 | 489 | Ordinary brier. N=940, baseline 0.2496842717, candidate 0.2496784508. |
| Ordinary midpoint, log loss | pass | 1.1659490224525e-05 | 489 | Ordinary log. N=940, baseline 0.6925154684, candidate 0.6925038089. |
| Sphere midpoint, Brier loss | pass | 5.8231599217584e-06 | 489 | Sphere brier. N=940, baseline 0.2496842621, candidate 0.2496784389. |
| Sphere midpoint, log loss | pass | 1.1664045577953e-05 | 489 | Sphere log. N=940, baseline 0.6925154491, candidate 0.6925037851. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=940, baseline 0.2496842717, candidate 0.2496784508. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=940, baseline 0.6925154491, candidate 0.6925037851. Score 1.1664045577953e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24218

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21218](../../question_series/browse/vision_enrichment.md#phase-21218) · [Earlier phase 21218](../../question_series/browse/vision_enrichment.md#phase-21218) (four_pass) · Follow [24219](#phase-24219) / [24220](#phase-24220)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -4.797918809904e-05 | 329 | Cross-fitted calibration. N=4037, baseline 0.2484379304, candidate 0.2484859096. |
| Evaluation Brier loss | pass | 8.4245617712919e-05 | 489 | Evaluation. N=3561, baseline 0.2494423285, candidate 0.2493580829. |
| Evaluation squared angular loss | pass | 0.00025784512559623 | 489 | Evaluation angular loss. N=3561, baseline 0.6147358102, candidate 0.6144779651. |
| Weakest evaluation block, Brier loss | fail | -0.0005133552369849 | 489 | Four block gains -0.0002720036, 0.0006972153, 0.0004256776, -0.0005133552. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2484379304, candidate 0.2484859096. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a cue-side switch from the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0002720036, 0.0006972153, 0.0004256776, -0.0005133552. Score -0.0005133552369849. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24219 and 24220. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 24219

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24218](#phase-24218) · [Earlier phase 21219](../../question_series/browse/vision_compression.md#phase-21219) (mixed) · Follow [24221](#phase-24221)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.027009680862357 | 1477 | Clue absent 652/1477, present 720/1537; direction +1. |
| Evaluation rate difference | fail | 0.027655498491889 | 1305 | Clue absent 609/1316, present 640/1305; direction +1. |
| Matched evaluation difference | fail | 0.027304574295738 | 2621 | Matched 2621/2621 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.026889214966985 | 1305 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 652/1477, present 720/1537; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.026889214966985. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24221. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24220

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24218](#phase-24218) · [Earlier phase 21220](../../question_series/browse/vision_sphere.md#phase-21220) (mixed) · Follow [24222](#phase-24222)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.025091335217481 | 489 | Clue absent 246/534, present 213/489; direction -1. |
| Evaluation rate difference | fail | -0.0004712193707409 | 456 | Clue absent 208/456, present 221/484; direction -1. |
| Matched evaluation difference | fail | -0.0013483463278037 | 940 | Matched 940/940 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0026642018268813 | 456 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 246/534, present 213/489; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0026642018268813. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24222. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24221

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24219](#phase-24219) · [Earlier phase 21221](../../question_series/browse/vision_erasure.md#phase-21221) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00021221166933993 | 1477 | Ordinary brier. N=2621, baseline 0.249769178, candidate 0.2499813897. |
| Ordinary midpoint, log loss | fail | -0.00042755976041631 | 1477 | Ordinary log. N=2621, baseline 0.6926889251, candidate 0.6931164848. |
| Sphere midpoint, Brier loss | fail | -0.00021214520379376 | 1477 | Sphere brier. N=2621, baseline 0.2497693452, candidate 0.2499814904. |
| Sphere midpoint, log loss | fail | -0.000427426025707 | 1477 | Sphere log. N=2621, baseline 0.6926892622, candidate 0.6931166882. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2621, baseline 0.249769178, candidate 0.2499813897. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2621, baseline 0.6926892622, candidate 0.6931166882. Score -0.000427426025707. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24222

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24220](#phase-24220) · [Earlier phase 21222](../../question_series/browse/vision_overlap.md#phase-21222) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -2.3250875507003e-05 | 489 | Ordinary brier. N=940, baseline 0.2482050607, candidate 0.2482283116. |
| Ordinary midpoint, log loss | fail | -4.6846780001886e-05 | 489 | Ordinary log. N=940, baseline 0.6895549077, candidate 0.6896017545. |
| Sphere midpoint, Brier loss | fail | -2.320818825774e-05 | 489 | Sphere brier. N=940, baseline 0.2482051387, candidate 0.2482283469. |
| Sphere midpoint, log loss | fail | -4.6760270413393e-05 | 489 | Sphere log. N=940, baseline 0.6895550658, candidate 0.6896018261. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=940, baseline 0.2482050607, candidate 0.2482283116. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=940, baseline 0.6895550658, candidate 0.6896018261. Score -4.6760270413393e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).
