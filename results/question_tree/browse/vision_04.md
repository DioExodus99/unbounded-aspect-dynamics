# First-person visual reports · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24223

First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21223](../../question_series/browse/vision_enrichment.md#phase-21223) · [Earlier phase 21223](../../question_series/browse/vision_enrichment.md#phase-21223) (four_fail) · Follow [24224](#phase-24224) / [24225](#phase-24225)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00011036269979395 | 70 | Cross-fitted calibration. N=4037, baseline 0.2500780658, candidate 0.2499677031. |
| Evaluation Brier loss | fail | -0.0001069102899231 | 100 | Evaluation. N=3561, baseline 0.2501274015, candidate 0.2502343118. |
| Evaluation squared angular loss | fail | -7.1397742346213e-05 | 100 | Evaluation angular loss. N=3561, baseline 0.6168558536, candidate 0.6169272514. |
| Weakest evaluation block, Brier loss | fail | -0.00071494547462841 | 100 | Four block gains 0.0002200212, -0.0007149455, 9.879556e-05, -0.0002679429. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2500780658, candidate 0.2499677031. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a target present on the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0002200212, -0.0007149455, 9.879556e-05, -0.0002679429. Score -0.00071494547462841. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24224 and 24225. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24224

First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24223](#phase-24223) · [Earlier phase 21224](../../question_series/browse/vision_compression.md#phase-21224) (mixed) · Follow [24226](#phase-24226)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.029377482544389 | 291 | Clue absent 132/291, present 1320/2733; direction +1. |
| Evaluation rate difference | fail | 0.0043013771499498 | 280 | Clue absent 137/280, present 1193/2417; direction +1. |
| Matched evaluation difference | fail | 0.0044362229450396 | 2697 | Matched 2697/2697 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.00072994857852119 | 280 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 132/291, present 1320/2733; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.00072994857852119. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24226. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24225

First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24223](#phase-24223) · [Earlier phase 21225](../../question_series/browse/vision_sphere.md#phase-21225) (four_fail) · Follow [24227](#phase-24227)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.07026286966046 | 100 | Clue absent 45/100, present 475/913; direction +1. |
| Evaluation rate difference | fail | 0.014752666708253 | 82 | Clue absent 40/82, present 393/782; direction +1. |
| Matched evaluation difference | fail | 0.012042589223242 | 864 | Matched 864/864 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0025575447570332 | 82 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 45/100, present 475/913; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0025575447570332. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24227. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24226

First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24224](#phase-24224) · [Earlier phase 21226](../../question_series/browse/vision_erasure.md#phase-21226) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 1.1844206751543e-05 | 291 | Ordinary brier. N=2697, baseline 0.250132177, candidate 0.2501203328. |
| Ordinary midpoint, log loss | pass | 2.3860394280706e-05 | 291 | Ordinary log. N=2697, baseline 0.6934120376, candidate 0.6933881772. |
| Sphere midpoint, Brier loss | pass | 1.1899405865712e-05 | 291 | Sphere brier. N=2697, baseline 0.2501322323, candidate 0.2501203328. |
| Sphere midpoint, log loss | pass | 2.3971267099077e-05 | 291 | Sphere log. N=2697, baseline 0.6934121485, candidate 0.6933881772. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2697, baseline 0.250132177, candidate 0.2501203328. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2697, baseline 0.6934121485, candidate 0.6933881772. Score 2.3971267099077e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24227

First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24225](#phase-24225) · [Earlier phase 21227](../../question_series/browse/vision_overlap.md#phase-21227) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -3.0409957152921e-05 | 100 | Ordinary brier. N=864, baseline 0.2501662767, candidate 0.2501966866. |
| Ordinary midpoint, log loss | fail | -6.0822432840113e-05 | 100 | Ordinary log. N=864, baseline 0.6934799667, candidate 0.6935407892. |
| Sphere midpoint, Brier loss | fail | -3.0374538633027e-05 | 100 | Sphere brier. N=864, baseline 0.2501663273, candidate 0.2501967019. |
| Sphere midpoint, log loss | fail | -6.0751502159118e-05 | 100 | Sphere log. N=864, baseline 0.6934800682, candidate 0.6935408197. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=864, baseline 0.2501662767, candidate 0.2501966866. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=864, baseline 0.6934800682, candidate 0.6935408197. Score -6.0751502159118e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24228

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21228](../../question_series/browse/vision_enrichment.md#phase-21228) · [Earlier phase 21228](../../question_series/browse/vision_enrichment.md#phase-21228) (mixed) · Follow [24229](#phase-24229) / [24230](#phase-24230)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 4.958746244399e-06 | 356 | Cross-fitted calibration. N=4037, baseline 0.2480417363, candidate 0.2480367775. |
| Evaluation Brier loss | pass | 2.213608364951e-05 | 496 | Evaluation. N=3561, baseline 0.249506325, candidate 0.249484189. |
| Evaluation squared angular loss | pass | 6.7801070693596e-05 | 496 | Evaluation angular loss. N=3561, baseline 0.6148441188, candidate 0.6147763177. |
| Weakest evaluation block, Brier loss | fail | -0.00019715022808375 | 496 | Four block gains -0.0001971502, 0.0002276197, 2.194539e-07, 0.0001709731. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2480417363, candidate 0.2480367775. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a rightward spatial cue]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0001971502, 0.0002276197, 2.194539e-07, 0.0001709731. Score -0.00019715022808375. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24229 and 24230. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24229

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24228](#phase-24228) · [Earlier phase 21229](../../question_series/browse/vision_compression.md#phase-21229) (mixed) · Follow [24231](#phase-24231)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.016105557546002 | 1497 | Clue absent 669/1497, present 707/1527; direction +1. |
| Evaluation rate difference | fail | 0.0069300930574787 | 1346 | Clue absent 629/1351, present 636/1346; direction +1. |
| Matched evaluation difference | fail | 0.0091789122594391 | 2697 | Matched 2697/2697 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0061871510069587 | 1346 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 669/1497, present 707/1527; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0061871510069587. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24231. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24230

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24228](#phase-24228) · [Earlier phase 21230](../../question_series/browse/vision_sphere.md#phase-21230) (mixed) · Follow [24232](#phase-24232)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0070467024396331 | 496 | Clue absent 234/517, present 221/496; direction -1. |
| Evaluation rate difference | fail | 0.039556317650841 | 430 | Clue absent 216/434, present 197/430; direction -1. |
| Matched evaluation difference | fail | 0.043624452253894 | 864 | Matched 864/864 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.037230736255492 | 430 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 234/517, present 221/496; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.037230736255492. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24232. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24231

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24229](#phase-24229) · [Earlier phase 21231](../../question_series/browse/vision_erasure.md#phase-21231) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00023507813499871 | 1485 | Ordinary brier. N=2697, baseline 0.2492268367, candidate 0.2494619149. |
| Ordinary midpoint, log loss | fail | -0.00047431576465884 | 1485 | Ordinary log. N=2697, baseline 0.6916021999, candidate 0.6920765157. |
| Sphere midpoint, Brier loss | fail | -0.0002351771089274 | 1485 | Sphere brier. N=2697, baseline 0.2492268782, candidate 0.2494620553. |
| Sphere midpoint, log loss | fail | -0.00047451621026329 | 1485 | Sphere log. N=2697, baseline 0.6916022836, candidate 0.6920767998. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2697, baseline 0.2492268367, candidate 0.2494619149. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [signed target contrast above the calibration median]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2697, baseline 0.6916022836, candidate 0.6920767998. Score -0.00047451621026329. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24232

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24230](#phase-24230) · [Earlier phase 21232](../../question_series/browse/vision_overlap.md#phase-21232) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -6.056885318495e-05 | 100 | Ordinary brier. N=864, baseline 0.2502795109, candidate 0.2503400798. |
| Ordinary midpoint, log loss | fail | -0.00012233009519058 | 100 | Ordinary log. N=864, baseline 0.6937162328, candidate 0.6938385629. |
| Sphere midpoint, Brier loss | fail | -6.0551642182383e-05 | 100 | Sphere brier. N=864, baseline 0.2502795286, candidate 0.2503400803. |
| Sphere midpoint, log loss | fail | -0.00012229532892638 | 100 | Sphere log. N=864, baseline 0.6937162685, candidate 0.6938385639. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=864, baseline 0.2502795109, candidate 0.2503400798. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=864, baseline 0.6937162685, candidate 0.6938385639. Score -0.00012229532892638. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24233

First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21233](../../question_series/browse/vision_enrichment.md#phase-21233) · [Earlier phase 21233](../../question_series/browse/vision_enrichment.md#phase-21233) (mixed) · Follow [24234](#phase-24234) / [24235](#phase-24235)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -8.3571561125484e-05 | 65 | Cross-fitted calibration. N=4037, baseline 0.250087674, candidate 0.2501712456. |
| Evaluation Brier loss | fail | -0.00017626085941325 | 90 | Evaluation. N=3561, baseline 0.2500792127, candidate 0.2502554736. |
| Evaluation squared angular loss | fail | -0.00015733699095954 | 90 | Evaluation angular loss. N=3561, baseline 0.6168912485, candidate 0.6170485854. |
| Weakest evaluation block, Brier loss | fail | -0.00053740039837769 | 90 | Four block gains -2.054921e-05, -0.0001383055, -0.000116377, -0.0005374004. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.250087674, candidate 0.2501712456. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a cue-side switch from the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -2.054921e-05, -0.0001383055, -0.000116377, -0.0005374004. Score -0.00053740039837769. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24234 and 24235. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24234

First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24233](#phase-24233) · [Earlier phase 21234](../../question_series/browse/vision_compression.md#phase-21234) (mixed) · Follow [24236](#phase-24236)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.013418129489558 | 1911 | Clue absent 919/1911, present 957/1936; direction +1. |
| Evaluation rate difference | fail | 0.024820670983588 | 1690 | Clue absent 818/1690, present 863/1696; direction +1. |
| Matched evaluation difference | fail | 0.025729055588477 | 3386 | Matched 3386/3386 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.024228955007257 | 1690 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 919/1911, present 957/1936; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.024228955007257. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24236. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24235

First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24233](#phase-24233) · [Earlier phase 21235](../../question_series/browse/vision_sphere.md#phase-21235) (mixed) · Follow [24237](#phase-24237)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.11666666666667 | 90 | Clue absent 45/100, present 51/90; direction +1. |
| Evaluation rate difference | fail | -0.036191974822974 | 82 | Clue absent 40/82, present 42/93; direction +1. |
| Matched evaluation difference | fail | -0.042099681866384 | 175 | Matched 175/175 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.048387096774194 | 82 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 45/100, present 51/90; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.048387096774194. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24237. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24236

First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24234](#phase-24234) · [Earlier phase 21236](../../question_series/browse/vision_erasure.md#phase-21236) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -6.9251465626585e-05 | 1911 | Ordinary brier. N=3386, baseline 0.2499931553, candidate 0.2500624067. |
| Ordinary midpoint, log loss | fail | -0.00013857010878393 | 1911 | Ordinary log. N=3386, baseline 0.6931334783, candidate 0.6932720484. |
| Sphere midpoint, Brier loss | fail | -6.9247989260668e-05 | 1911 | Sphere brier. N=3386, baseline 0.2499931588, candidate 0.2500624068. |
| Sphere midpoint, log loss | fail | -0.00013856315392302 | 1911 | Sphere log. N=3386, baseline 0.6931334853, candidate 0.6932720485. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3386, baseline 0.2499931553, candidate 0.2500624067. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=3386, baseline 0.6931334853, candidate 0.6932720485. Score -0.00013856315392302. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24237

First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24235](#phase-24235) · [Earlier phase 21237](../../question_series/browse/vision_overlap.md#phase-21237) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00093096425440986 | 43 | Ordinary brier. N=175, baseline 0.2524796207, candidate 0.2515486565. |
| Ordinary midpoint, log loss | pass | 0.0018023523367036 | 43 | Ordinary log. N=175, baseline 0.6981161602, candidate 0.6963138079. |
| Sphere midpoint, Brier loss | pass | 0.00087331575887545 | 43 | Sphere brier. N=175, baseline 0.2524858307, candidate 0.2516125149. |
| Sphere midpoint, log loss | pass | 0.0016829807606976 | 43 | Sphere log. N=175, baseline 0.6981286415, candidate 0.6964456607. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=175, baseline 0.2524796207, candidate 0.2515486565. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a rightward spatial cue]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=175, baseline 0.6981286415, candidate 0.6964456607. Score 0.0016829807606976. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24238

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21238](../../question_series/browse/vision_enrichment.md#phase-21238) · [Earlier phase 21238](../../question_series/browse/vision_enrichment.md#phase-21238) (mixed) · Follow [24239](#phase-24239) / [24240](#phase-24240)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 5.3838597663114e-06 | 64 | Cross-fitted calibration. N=4037, baseline 0.2479358138, candidate 0.2479304299. |
| Evaluation Brier loss | fail | -3.1683206664052e-05 | 92 | Evaluation. N=3561, baseline 0.249507823, candidate 0.2495395062. |
| Evaluation squared angular loss | fail | -3.2967626278135e-05 | 92 | Evaluation angular loss. N=3561, baseline 0.6148374293, candidate 0.6148703969. |
| Weakest evaluation block, Brier loss | fail | -0.00017404747544131 | 92 | Four block gains -0.0001678767, 6.855323e-05, -0.0001740475, 0.0002768825. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2479358138, candidate 0.2479304299. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a rightward spatial cue]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0001678767, 6.855323e-05, -0.0001740475, 0.0002768825. Score -0.00017404747544131. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24239 and 24240. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24239

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24238](#phase-24238) · [Earlier phase 21239](../../question_series/browse/vision_compression.md#phase-21239) (mixed) · Follow [24241](#phase-24241)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0094680895919667 | 1916 | Clue absent 858/1916, present 883/1931; direction +1. |
| Evaluation rate difference | fail | -0.0070733715753186 | 1676 | Clue absent 812/1710, present 784/1676; direction +1. |
| Matched evaluation difference | fail | -0.0074806663118827 | 3386 | Matched 3386/3386 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0076700302865358 | 1676 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 858/1916, present 883/1931; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0076700302865358. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24241. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24240

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24238](#phase-24238) · [Earlier phase 21240](../../question_series/browse/vision_sphere.md#phase-21240) (four_fail) · Follow [24242](#phase-24242)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.029946761313221 | 92 | Clue absent 45/98, present 45/92; direction +1. |
| Evaluation rate difference | fail | 0.05 | 75 | Clue absent 33/75, present 49/100; direction +1. |
| Matched evaluation difference | fail | 0.058461538461538 | 175 | Matched 175/175 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.036666666666667 | 75 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 45/98, present 45/92; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.036666666666667. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24242. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24241

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24239](#phase-24239) · [Earlier phase 21241](../../question_series/browse/vision_erasure.md#phase-21241) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 9.2016961658836e-05 | 1911 | Ordinary brier. N=3386, baseline 0.2495553475, candidate 0.2494633305. |
| Ordinary midpoint, log loss | pass | 0.00018565149496086 | 1911 | Ordinary log. N=3386, baseline 0.6922623537, candidate 0.6920767022. |
| Sphere midpoint, Brier loss | pass | 9.2004697047815e-05 | 1911 | Sphere brier. N=3386, baseline 0.249555368, candidate 0.2494633633. |
| Sphere midpoint, log loss | pass | 0.00018562679078382 | 1911 | Sphere log. N=3386, baseline 0.6922623951, candidate 0.6920767683. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3386, baseline 0.2495553475, candidate 0.2494633305. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3386, baseline 0.6922623951, candidate 0.6920767683. Score 0.00018562679078382. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24242

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24240](#phase-24240) · [Earlier phase 21242](../../question_series/browse/vision_overlap.md#phase-21242) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.0014754977035928 | 90 | Ordinary brier. N=175, baseline 0.2487466795, candidate 0.2502221772. |
| Ordinary midpoint, log loss | fail | -0.0029590163408578 | 90 | Ordinary log. N=175, baseline 0.6906376519, candidate 0.6935966682. |
| Sphere midpoint, Brier loss | fail | -0.0014757686124382 | 90 | Sphere brier. N=175, baseline 0.2487466233, candidate 0.2502223919. |
| Sphere midpoint, log loss | fail | -0.0029595640174455 | 90 | Sphere log. N=175, baseline 0.6906375389, candidate 0.6935971029. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=175, baseline 0.2487466795, candidate 0.2502221772. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=175, baseline 0.6906375389, candidate 0.6935971029. Score -0.0029595640174455. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24243

First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21243](../../question_series/browse/vision_enrichment.md#phase-21243) · [Earlier phase 21243](../../question_series/browse/vision_enrichment.md#phase-21243) (four_pass) · Follow [24244](#phase-24244) / [24245](#phase-24245)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00052639842835517 | 329 | Cross-fitted calibration. N=4037, baseline 0.2503712282, candidate 0.2498448298. |
| Evaluation Brier loss | fail | -0.00025031729496364 | 496 | Evaluation. N=3561, baseline 0.2499048398, candidate 0.2501551571. |
| Evaluation squared angular loss | pass | 4.6193862978661e-05 | 496 | Evaluation angular loss. N=3561, baseline 0.6165686403, candidate 0.6165224464. |
| Weakest evaluation block, Brier loss | fail | -0.0019602466486554 | 496 | Four block gains -0.001411467, -0.001960247, -0.0003305391, 0.003389656. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2503712282, candidate 0.2498448298. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001411467, -0.001960247, -0.0003305391, 0.003389656. Score -0.0019602466486554. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24244 and 24245. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 24244

First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24243](#phase-24243) · [Earlier phase 21244](../../question_series/browse/vision_compression.md#phase-21244) (mixed) · Follow [24246](#phase-24246)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.040788896203643 | 1488 | Clue absent 766/1488, present 720/1519; direction -1. |
| Evaluation rate difference | fail | 0.02201671695226 | 1307 | Clue absent 679/1325, present 641/1307; direction -1. |
| Matched evaluation difference | fail | 0.022138482538676 | 2632 | Matched 2632/2632 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.021251606011174 | 1307 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 766/1488, present 720/1519; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.021251606011174. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24246. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24245

First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24243](#phase-24243) · [Earlier phase 21245](../../question_series/browse/vision_sphere.md#phase-21245) (four_pass) · Follow [24247](#phase-24247)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.081800471185212 | 496 | Clue absent 273/534, present 213/496; direction -1. |
| Evaluation rate difference | fail | 0.015304513927525 | 456 | Clue absent 221/456, present 222/473; direction -1. |
| Matched evaluation difference | fail | 0.014626758926604 | 929 | Matched 929/929 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.013111531471385 | 456 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 273/534, present 213/496; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.013111531471385. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24247. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24246

First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24244](#phase-24244) · [Earlier phase 21246](../../question_series/browse/vision_erasure.md#phase-21246) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -6.0047840521715e-05 | 300 | Ordinary brier. N=2632, baseline 0.2499284742, candidate 0.2499885221. |
| Ordinary midpoint, log loss | fail | -0.00012003104788993 | 300 | Ordinary log. N=2632, baseline 0.693004152, candidate 0.6931241831. |
| Sphere midpoint, Brier loss | fail | -6.002869691582e-05 | 300 | Sphere brier. N=2632, baseline 0.249928487, candidate 0.2499885157. |
| Sphere midpoint, log loss | fail | -0.0001199926963773 | 300 | Sphere log. N=2632, baseline 0.6930041776, candidate 0.6931241703. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2632, baseline 0.2499284742, candidate 0.2499885221. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2632, baseline 0.6930041776, candidate 0.6931241703. Score -0.0001199926963773. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24247

First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24245](#phase-24245) · [Earlier phase 21247](../../question_series/browse/vision_overlap.md#phase-21247) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00026801547430458 | 91 | Ordinary brier. N=929, baseline 0.2496057099, candidate 0.2498737254. |
| Ordinary midpoint, log loss | fail | -0.00053939356233557 | 91 | Ordinary log. N=929, baseline 0.6923606531, candidate 0.6929000467. |
| Sphere midpoint, Brier loss | fail | -0.00026854663052114 | 91 | Sphere brier. N=929, baseline 0.2496065116, candidate 0.2498750582. |
| Sphere midpoint, log loss | fail | -0.00054047181796923 | 91 | Sphere log. N=929, baseline 0.6923622731, candidate 0.6929027449. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=929, baseline 0.2496057099, candidate 0.2498737254. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=929, baseline 0.6923622731, candidate 0.6929027449. Score -0.00054047181796923. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24248

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21248](../../question_series/browse/vision_enrichment.md#phase-21248) · [Earlier phase 21248](../../question_series/browse/vision_enrichment.md#phase-21248) (four_pass) · Follow [24249](#phase-24249) / [24250](#phase-24250)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -4.1962612800317e-05 | 323 | Cross-fitted calibration. N=4037, baseline 0.2480388864, candidate 0.248080849. |
| Evaluation Brier loss | fail | -0.00018049672935386 | 501 | Evaluation. N=3561, baseline 0.249487097, candidate 0.2496675937. |
| Evaluation squared angular loss | fail | -0.000273142804183 | 501 | Evaluation angular loss. N=3561, baseline 0.614777526, candidate 0.6150506688. |
| Weakest evaluation block, Brier loss | fail | -0.00034047811196239 | 501 | Four block gains -0.0001375966, 9.158534e-05, -0.0003404781, -0.0002942564. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2480388864, candidate 0.248080849. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a rightward spatial cue]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0001375966, 9.158534e-05, -0.0003404781, -0.0002942564. Score -0.00034047811196239. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24249 and 24250. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24249

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24248](#phase-24248) · [Earlier phase 21249](../../question_series/browse/vision_compression.md#phase-21249) (mixed) · Follow [24251](#phase-24251)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.017094595610908 | 1494 | Clue absent 680/1513, present 697/1494; direction +1. |
| Evaluation rate difference | fail | -0.016635688591746 | 1276 | Clue absent 615/1276, present 631/1356; direction +1. |
| Matched evaluation difference | fail | -0.017011079059938 | 2632 | Matched 2632/2632 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.017419387651307 | 1276 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 680/1513, present 697/1494; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.017419387651307. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24251. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24250

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24248](#phase-24248) · [Earlier phase 21250](../../question_series/browse/vision_sphere.md#phase-21250) (mixed) · Follow [24252](#phase-24252)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0084368125752276 | 501 | Clue absent 223/501, present 231/529; direction -1. |
| Evaluation rate difference | fail | -0.029085976237253 | 420 | Clue absent 230/509, present 202/420; direction -1. |
| Matched evaluation difference | fail | -0.029052137008805 | 929 | Matched 929/929 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.031466928618206 | 420 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 223/501, present 231/529; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.031466928618206. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24252. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24251

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24249](#phase-24249) · [Earlier phase 21251](../../question_series/browse/vision_erasure.md#phase-21251) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 6.470428055716e-05 | 1488 | Ordinary brier. N=2632, baseline 0.2496158109, candidate 0.2495511067. |
| Ordinary midpoint, log loss | pass | 0.00013041986989204 | 1488 | Ordinary log. N=2632, baseline 0.6923821714, candidate 0.6922517515. |
| Sphere midpoint, Brier loss | pass | 6.4728317043711e-05 | 1488 | Sphere brier. N=2632, baseline 0.2496158614, candidate 0.249551133. |
| Sphere midpoint, log loss | pass | 0.00013046838897757 | 1488 | Sphere log. N=2632, baseline 0.6923822731, candidate 0.6922518047. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2632, baseline 0.2496158109, candidate 0.2495511067. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the second target orientation code]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2632, baseline 0.6923822731, candidate 0.6922518047. Score 0.00013046838897757. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24252

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24250](#phase-24250) · [Earlier phase 21252](../../question_series/browse/vision_overlap.md#phase-21252) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00027560609036464 | 91 | Ordinary brier. N=929, baseline 0.2494121798, candidate 0.2496877859. |
| Ordinary midpoint, log loss | fail | -0.00056402609743145 | 91 | Ordinary log. N=929, baseline 0.6919836037, candidate 0.6925476298. |
| Sphere midpoint, Brier loss | fail | -0.00027723777460614 | 91 | Sphere brier. N=929, baseline 0.2494122045, candidate 0.2496894423. |
| Sphere midpoint, log loss | fail | -0.00056737815037433 | 91 | Sphere log. N=929, baseline 0.6919836539, candidate 0.692551032. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=929, baseline 0.2494121798, candidate 0.2496877859. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=929, baseline 0.6919836539, candidate 0.692551032. Score -0.00056737815037433. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24253

First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21253](../../question_series/browse/vision_enrichment.md#phase-21253) · [Earlier phase 21253](../../question_series/browse/vision_enrichment.md#phase-21253) (four_pass) · Follow [24254](#phase-24254) / [24255](#phase-24255)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00045960944006837 | 52 | Cross-fitted calibration. N=4037, baseline 0.2500920214, candidate 0.249632412. |
| Evaluation Brier loss | fail | -0.00040409788832718 | 87 | Evaluation. N=3561, baseline 0.2503074629, candidate 0.2507115608. |
| Evaluation squared angular loss | fail | -0.00022246563160833 | 87 | Evaluation angular loss. N=3561, baseline 0.6170787504, candidate 0.6173012161. |
| Weakest evaluation block, Brier loss | fail | -0.0016849896396866 | 87 | Four block gains -0.00168499, -0.001466245, -0.0005758228, 0.002877213. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2500920214, candidate 0.249632412. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.00168499, -0.001466245, -0.0005758228, 0.002877213. Score -0.0016849896396866. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24254 and 24255. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24254

First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24253](#phase-24253) · [Earlier phase 21254](../../question_series/browse/vision_compression.md#phase-21254) (mixed) · Follow [24256](#phase-24256)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.046950259740957 | 1924 | Clue absent 997/1935, present 901/1924; direction -1. |
| Evaluation rate difference | fail | 0.024993036674457 | 1678 | Clue absent 856/1686, present 810/1678; direction -1. |
| Matched evaluation difference | fail | 0.02427048743553 | 3364 | Matched 3364/3364 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.024397089117842 | 1678 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 997/1935, present 901/1924; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.024397089117842. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24256. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24255

First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24253](#phase-24253) · [Earlier phase 21255](../../question_series/browse/vision_sphere.md#phase-21255) (mixed) · Follow [24257](#phase-24257)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.1311102690413 | 87 | Clue absent 42/87, present 32/91; direction -1. |
| Evaluation rate difference | fail | -0.056449948400413 | 95 | Clue absent 44/95, present 53/102; direction -1. |
| Matched evaluation difference | fail | -0.067133576825494 | 197 | Matched 197/197 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.066976264189886 | 95 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 42/87, present 32/91; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.066976264189886. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24257. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24256

First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24254](#phase-24254) · [Earlier phase 21256](../../question_series/browse/vision_erasure.md#phase-21256) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -5.0909792758874e-05 | 1920 | Ordinary brier. N=3364, baseline 0.2498334216, candidate 0.2498843314. |
| Ordinary midpoint, log loss | fail | -0.0001018217547224 | 1920 | Ordinary log. N=3364, baseline 0.6928139739, candidate 0.6929157957. |
| Sphere midpoint, Brier loss | fail | -5.0898023147034e-05 | 1920 | Sphere brier. N=3364, baseline 0.2498334321, candidate 0.2498843301. |
| Sphere midpoint, log loss | fail | -0.00010179816554945 | 1920 | Sphere log. N=3364, baseline 0.692813995, candidate 0.6929157932. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3364, baseline 0.2498334216, candidate 0.2498843314. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=3364, baseline 0.692813995, candidate 0.6929157932. Score -0.00010179816554945. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24257

First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24255](#phase-24255) · [Earlier phase 21257](../../question_series/browse/vision_overlap.md#phase-21257) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00083257062262704 | 39 | Ordinary brier. N=197, baseline 0.2586543993, candidate 0.2578218286. |
| Ordinary midpoint, log loss | pass | 0.0016456547269541 | 39 | Ordinary log. N=197, baseline 0.7109211142, candidate 0.7092754595. |
| Sphere midpoint, Brier loss | pass | 0.00080466977329541 | 39 | Sphere brier. N=197, baseline 0.2586897204, candidate 0.2578850507. |
| Sphere midpoint, log loss | pass | 0.0015838962260337 | 39 | Sphere log. N=197, baseline 0.7109955929, candidate 0.7094116967. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=197, baseline 0.2586543993, candidate 0.2578218286. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a rightward spatial cue]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=197, baseline 0.7109955929, candidate 0.7094116967. Score 0.0015838962260337. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24258

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21258](../../question_series/browse/vision_enrichment.md#phase-21258) · [Earlier phase 21258](../../question_series/browse/vision_enrichment.md#phase-21258) (four_pass) · Follow [24259](#phase-24259) / [24260](#phase-24260)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00010509258247121 | 48 | Cross-fitted calibration. N=4037, baseline 0.2479278305, candidate 0.2478227379. |
| Evaluation Brier loss | fail | -0.0003172652767294 | 85 | Evaluation. N=3561, baseline 0.2496462726, candidate 0.2499635379. |
| Evaluation squared angular loss | fail | -0.00042957206452576 | 85 | Evaluation angular loss. N=3561, baseline 0.6149392322, candidate 0.6153688043. |
| Weakest evaluation block, Brier loss | fail | -0.00060729948878968 | 85 | Four block gains -5.238281e-05, -8.095533e-05, -0.0005601195, -0.0006072995. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2479278305, candidate 0.2478227379. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a rightward spatial cue]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -5.238281e-05, -8.095533e-05, -0.0005601195, -0.0006072995. Score -0.00060729948878968. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24259 and 24260. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24259

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24258](#phase-24258) · [Earlier phase 21259](../../question_series/browse/vision_compression.md#phase-21259) (mixed) · Follow [24261](#phase-24261)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.015311700067419 | 1929 | Clue absent 865/1929, present 895/1930; direction +1. |
| Evaluation rate difference | fail | -0.0072701360287412 | 1678 | Clue absent 801/1686, present 785/1678; direction +1. |
| Matched evaluation difference | fail | -0.0072024787991352 | 3364 | Matched 3364/3364 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0078660835853562 | 1678 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 865/1929, present 895/1930; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0078660835853562. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24261. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24260

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24258](#phase-24258) · [Earlier phase 21260](../../question_series/browse/vision_sphere.md#phase-21260) (mixed) · Follow [24262](#phase-24262)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.092220113851992 | 85 | Clue absent 38/85, present 33/93; direction -1. |
| Evaluation rate difference | fail | -0.045351473922902 | 98 | Clue absent 44/99, present 48/98; direction -1. |
| Matched evaluation difference | fail | -0.056310624859012 | 197 | Matched 197/197 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.055555555555556 | 98 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 38/85, present 33/93; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.055555555555556. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24262. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24261

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24259](#phase-24259) · [Earlier phase 21261](../../question_series/browse/vision_erasure.md#phase-21261) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.000125695567991 | 1920 | Ordinary brier. N=3364, baseline 0.2494645758, candidate 0.2493388802. |
| Ordinary midpoint, log loss | pass | 0.00025337355763833 | 1920 | Ordinary log. N=3364, baseline 0.6920791591, candidate 0.6918257855. |
| Sphere midpoint, Brier loss | pass | 0.00012570492107472 | 1920 | Sphere brier. N=3364, baseline 0.2494646173, candidate 0.2493389124. |
| Sphere midpoint, log loss | pass | 0.00025339252150536 | 1920 | Sphere log. N=3364, baseline 0.6920792428, candidate 0.6918258503. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3364, baseline 0.2494645758, candidate 0.2493388802. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3364, baseline 0.6920792428, candidate 0.6918258503. Score 0.00025339252150536. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24262

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24260](#phase-24260) · [Earlier phase 21262](../../question_series/browse/vision_overlap.md#phase-21262) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00035630614216364 | 85 | Ordinary brier. N=197, baseline 0.2548436069, candidate 0.2551999131. |
| Ordinary midpoint, log loss | fail | -0.0007515870564625 | 85 | Ordinary log. N=197, baseline 0.7032460394, candidate 0.7039976264. |
| Sphere midpoint, Brier loss | fail | -0.00035920764938607 | 85 | Sphere brier. N=197, baseline 0.2548589518, candidate 0.2552181595. |
| Sphere midpoint, log loss | fail | -0.00075783655270911 | 85 | Sphere log. N=197, baseline 0.7032785254, candidate 0.7040363619. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=197, baseline 0.2548436069, candidate 0.2551999131. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the second target orientation code]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=197, baseline 0.7032785254, candidate 0.7040363619. Score -0.00075783655270911. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24263

First-person visual reports · an explicit seen report · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21263](../../question_series/browse/vision_enrichment.md#phase-21263) · [Earlier phase 21263](../../question_series/browse/vision_enrichment.md#phase-21263) (four_pass) · Follow [24264](#phase-24264) / [24265](#phase-24265)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00046854071185676 | 70 | Cross-fitted calibration. N=4037, baseline 0.2499871578, candidate 0.249518617. |
| Evaluation Brier loss | fail | -0.00018297025960162 | 100 | Evaluation. N=3561, baseline 0.2499722258, candidate 0.2501551961. |
| Evaluation squared angular loss | pass | 9.2905872359328e-05 | 100 | Evaluation angular loss. N=3561, baseline 0.6166790648, candidate 0.6165861589. |
| Weakest evaluation block, Brier loss | fail | -0.0014901179538314 | 100 | Four block gains -0.001490118, -0.001054528, -0.0005608099, 0.003240542. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2499871578, candidate 0.249518617. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001490118, -0.001054528, -0.0005608099, 0.003240542. Score -0.0014901179538314. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24264 and 24265. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 24264

First-person visual reports · an explicit seen report · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24263](#phase-24263) · [Earlier phase 21264](../../question_series/browse/vision_compression.md#phase-21264) (mixed) · Follow [24266](#phase-24266)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.05305227606349 | 1909 | Clue absent 994/1922, present 886/1909; direction -1. |
| Evaluation rate difference | fail | 0.018954912837127 | 1683 | Clue absent 860/1699, present 820/1683; direction -1. |
| Matched evaluation difference | fail | 0.018957657138356 | 3382 | Matched 3382/3382 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.018360735772362 | 1683 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 994/1922, present 886/1909; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.018360735772362. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24266. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24265

First-person visual reports · an explicit seen report · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24263](#phase-24263) · [Earlier phase 21265](../../question_series/browse/vision_sphere.md#phase-21265) (four_pass) · Follow [24267](#phase-24267)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0066037735849057 | 100 | Clue absent 45/100, present 47/106; direction -1. |
| Evaluation rate difference | fail | 0.044505908976616 | 82 | Clue absent 40/82, present 43/97; direction -1. |
| Matched evaluation difference | fail | 0.027214869956805 | 179 | Matched 179/179 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.032310787025396 | 82 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 45/100, present 47/106; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.032310787025396. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24267. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24266

First-person visual reports · an explicit seen report · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24264](#phase-24264) · [Earlier phase 21266](../../question_series/browse/vision_erasure.md#phase-21266) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00011939350773016 | 1909 | Ordinary brier. N=3382, baseline 0.2499497906, candidate 0.2500691841. |
| Ordinary midpoint, log loss | fail | -0.00023871374227002 | 1909 | Ordinary log. N=3382, baseline 0.6930468879, candidate 0.6932856016. |
| Sphere midpoint, Brier loss | fail | -0.00011932091043235 | 1909 | Sphere brier. N=3382, baseline 0.2499498655, candidate 0.2500691864. |
| Sphere midpoint, log loss | fail | -0.0002385682324797 | 1909 | Sphere log. N=3382, baseline 0.693047038, candidate 0.6932856062. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3382, baseline 0.2499497906, candidate 0.2500691841. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=3382, baseline 0.693047038, candidate 0.6932856062. Score -0.0002385682324797. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24267

First-person visual reports · an explicit seen report · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24265](#phase-24265) · [Earlier phase 21267](../../question_series/browse/vision_overlap.md#phase-21267) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.001780263659926 | 98 | Ordinary brier. N=179, baseline 0.2488933663, candidate 0.25067363. |
| Ordinary midpoint, log loss | fail | -0.0036162458501395 | 98 | Ordinary log. N=179, baseline 0.6909352147, candidate 0.6945514605. |
| Sphere midpoint, Brier loss | fail | -0.0017871561066765 | 98 | Sphere brier. N=179, baseline 0.248893378, candidate 0.2506805341. |
| Sphere midpoint, log loss | fail | -0.0036304729333103 | 98 | Sphere log. N=179, baseline 0.6909352384, candidate 0.6945657114. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=179, baseline 0.2488933663, candidate 0.25067363. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=179, baseline 0.6909352384, candidate 0.6945657114. Score -0.0036304729333103. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24268

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21268](../../question_series/browse/vision_enrichment.md#phase-21268) · [Earlier phase 21268](../../question_series/browse/vision_enrichment.md#phase-21268) (mixed) · Follow [24269](#phase-24269) / [24270](#phase-24270)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 1.8353521631265e-05 | 67 | Cross-fitted calibration. N=4037, baseline 0.2480355501, candidate 0.2480171966. |
| Evaluation Brier loss | fail | -8.737825540564e-05 | 98 | Evaluation. N=3561, baseline 0.2494937005, candidate 0.2495810787. |
| Evaluation squared angular loss | fail | -5.2120729294836e-05 | 98 | Evaluation angular loss. N=3561, baseline 0.6148217729, candidate 0.6148738936. |
| Weakest evaluation block, Brier loss | fail | -0.00069703628188889 | 98 | Four block gains 0.0003334479, 8.769407e-05, -0.0006970363, -1.389384e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2480355501, candidate 0.2480171966. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a rightward spatial cue]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0003334479, 8.769407e-05, -0.0006970363, -1.389384e-05. Score -0.00069703628188889. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24269 and 24270. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24269

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24268](#phase-24268) · [Earlier phase 21269](../../question_series/browse/vision_compression.md#phase-21269) (mixed) · Follow [24271](#phase-24271)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.015898820977123 | 1915 | Clue absent 855/1916, present 885/1915; direction +1. |
| Evaluation rate difference | fail | -0.0025368461693413 | 1686 | Clue absent 801/1696, present 792/1686; direction +1. |
| Matched evaluation difference | fail | -0.0023862662011449 | 3382 | Matched 3382/3382 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.003129965979543 | 1686 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 855/1916, present 885/1915; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.003129965979543. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24271. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24270

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24268](#phase-24268) · [Earlier phase 21270](../../question_series/browse/vision_sphere.md#phase-21270) (mixed) · Follow [24272](#phase-24272)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.091647770219199 | 98 | Clue absent 48/98, present 43/108; direction -1. |
| Evaluation rate difference | fail | 0.038826466916355 | 89 | Clue absent 44/89, present 41/90; direction -1. |
| Matched evaluation difference | fail | 0.043355390129584 | 179 | Matched 179/179 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.027590511860175 | 89 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 48/98, present 43/108; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.027590511860175. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24272. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24271

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24269](#phase-24269) · [Earlier phase 21271](../../question_series/browse/vision_erasure.md#phase-21271) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 5.2453274296815e-06 | 1903 | Ordinary brier. N=3382, baseline 0.2494693223, candidate 0.249464077. |
| Ordinary midpoint, log loss | pass | 1.0698337783221e-05 | 1903 | Ordinary log. N=3382, baseline 0.6920892408, candidate 0.6920785425. |
| Sphere midpoint, Brier loss | pass | 5.2755180459108e-06 | 1903 | Sphere brier. N=3382, baseline 0.2494693727, candidate 0.2494640972. |
| Sphere midpoint, log loss | pass | 1.0759279901795e-05 | 1903 | Sphere log. N=3382, baseline 0.6920893425, candidate 0.6920785832. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=3382, baseline 0.2494693223, candidate 0.249464077. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [signed target contrast above the calibration median]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=3382, baseline 0.6920893425, candidate 0.6920785832. Score 1.0759279901795e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24272

First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24270](#phase-24270) · [Earlier phase 21272](../../question_series/browse/vision_overlap.md#phase-21272) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00018603652730126 | 98 | Ordinary brier. N=179, baseline 0.2500085859, candidate 0.2501946224. |
| Ordinary midpoint, log loss | fail | -0.00036212171417083 | 98 | Ordinary log. N=179, baseline 0.6931872479, candidate 0.6935493696. |
| Sphere midpoint, Brier loss | fail | -0.00018240173664552 | 98 | Sphere brier. N=179, baseline 0.2500123478, candidate 0.2501947495. |
| Sphere midpoint, log loss | fail | -0.00035470732314535 | 98 | Sphere log. N=179, baseline 0.6931949195, candidate 0.6935496268. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=179, baseline 0.2500085859, candidate 0.2501946224. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the second target orientation code]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=179, baseline 0.6931949195, candidate 0.6935496268. Score -0.00035470732314535. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).
