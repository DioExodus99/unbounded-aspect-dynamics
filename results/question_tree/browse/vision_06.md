# First-person visual reports · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24323

First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21323](../../question_series/browse/vision_enrichment.md#phase-21323) · [Earlier phase 21323](../../question_series/browse/vision_enrichment.md#phase-21323) (four_fail) · Follow [24324](#phase-24324) / [24325](#phase-24325)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00038184773848227 | 136 | Cross-fitted calibration. N=4037, baseline 0.2500922458, candidate 0.2497103981. |
| Evaluation Brier loss | fail | -0.0008922856046138 | 195 | Evaluation. N=3561, baseline 0.2499854947, candidate 0.2508777803. |
| Evaluation squared angular loss | fail | -0.001143160431198 | 195 | Evaluation angular loss. N=3561, baseline 0.6167060738, candidate 0.6178492343. |
| Weakest evaluation block, Brier loss | fail | -0.0017659076396133 | 195 | Four block gains -0.0003213609, -0.001765908, -0.0005586878, -0.00133147. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2500922458, candidate 0.2497103981. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a target present on the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0003213609, -0.001765908, -0.0005586878, -0.00133147. Score -0.0017659076396133. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24324 and 24325. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24324

First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24323](#phase-24323) · [Earlier phase 21324](../../question_series/browse/vision_compression.md#phase-21324) (mixed) · Follow [24326](#phase-24326)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.022363335173937 | 196 | Clue absent 98/196, present 865/1811; direction -1. |
| Evaluation rate difference | fail | -0.046209560598745 | 190 | Clue absent 85/190, present 807/1635; direction -1. |
| Matched evaluation difference | fail | -0.046842510228606 | 1825 | Matched 1825/1825 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.051472718493481 | 190 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 98/196, present 865/1811; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.051472718493481. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24326. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24325

First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24323](#phase-24323) · [Earlier phase 21325](../../question_series/browse/vision_sphere.md#phase-21325) (mixed) · Follow [24327](#phase-24327)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.10168378397261 | 195 | Clue absent 79/195, present 930/1835; direction +1. |
| Evaluation rate difference | fail | -0.036801879498007 | 172 | Clue absent 92/172, present 779/1564; direction +1. |
| Matched evaluation difference | fail | -0.041373534352253 | 1736 | Matched 1736/1736 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.04261583298638 | 172 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 79/195, present 930/1835; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.04261583298638. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24327. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24326

First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24324](#phase-24324) · [Earlier phase 21326](../../question_series/browse/vision_erasure.md#phase-21326) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 8.9462067192181e-05 | 196 | Ordinary brier. N=1825, baseline 0.2500603711, candidate 0.249970909. |
| Ordinary midpoint, log loss | pass | 0.00017896328317113 | 196 | Ordinary log. N=1825, baseline 0.6932683349, candidate 0.6930893716. |
| Sphere midpoint, Brier loss | pass | 8.9402794392263e-05 | 196 | Sphere brier. N=1825, baseline 0.2500603543, candidate 0.2499709515. |
| Sphere midpoint, log loss | pass | 0.00017884450083616 | 196 | Sphere log. N=1825, baseline 0.6932683012, candidate 0.6930894567. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1825, baseline 0.2500603711, candidate 0.249970909. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1825, baseline 0.6932683012, candidate 0.6930894567. Score 0.00017884450083616. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24327

First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24325](#phase-24325) · [Earlier phase 21327](../../question_series/browse/vision_overlap.md#phase-21327) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -6.8972988752081e-06 | 97 | Ordinary brier. N=1736, baseline 0.2505811443, candidate 0.2505880416. |
| Ordinary midpoint, log loss | fail | -1.8014681119727e-05 | 97 | Ordinary log. N=1736, baseline 0.6943138448, candidate 0.6943318595. |
| Sphere midpoint, Brier loss | fail | -1.0553224707333e-05 | 97 | Sphere brier. N=1736, baseline 0.2505845718, candidate 0.2505951251. |
| Sphere midpoint, log loss | fail | -2.5517078169224e-05 | 97 | Sphere log. N=1736, baseline 0.6943207657, candidate 0.6943462828. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1736, baseline 0.2505811443, candidate 0.2505880416. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a rightward spatial cue]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1736, baseline 0.6943207657, candidate 0.6943462828. Score -2.5517078169224e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24328

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21328](../../question_series/browse/vision_enrichment.md#phase-21328) · [Earlier phase 21328](../../question_series/browse/vision_enrichment.md#phase-21328) (four_fail) · Follow [24329](#phase-24329) / [24330](#phase-24330)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 7.5492854130776e-06 | 678 | Cross-fitted calibration. N=4037, baseline 0.2481471636, candidate 0.2481396143. |
| Evaluation Brier loss | fail | -4.6953198375804e-05 | 977 | Evaluation. N=3561, baseline 0.2494132101, candidate 0.2494601633. |
| Evaluation squared angular loss | fail | -4.4134106486737e-05 | 977 | Evaluation angular loss. N=3561, baseline 0.6146921372, candidate 0.6147362713. |
| Weakest evaluation block, Brier loss | fail | -0.00025903022049126 | 712 | Four block gains -0.0002551392, 5.024901e-05, -0.0002590302, 0.0004747869. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2481471636, candidate 0.2481396143. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a rightward spatial cue]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0002551392, 5.024901e-05, -0.0002590302, 0.0004747869. Score -0.00025903022049126. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24329 and 24330. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24329

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24328](#phase-24328) · [Earlier phase 21329](../../question_series/browse/vision_compression.md#phase-21329) (mixed) · Follow [24331](#phase-24331)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.018024266876012 | 977 | Clue absent 432/977, present 474/1030; direction +1. |
| Evaluation rate difference | fail | 0.00029424127784784 | 910 | Clue absent 415/915, present 413/910; direction +1. |
| Matched evaluation difference | fail | 0.0026488503528765 | 1825 | Matched 1825/1825 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.00080465982105326 | 910 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 432/977, present 474/1030; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.00080465982105326. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24331. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24330

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24328](#phase-24328) · [Earlier phase 21330](../../question_series/browse/vision_sphere.md#phase-21330) (mixed) · Follow [24332](#phase-24332)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0030056101485713 | 993 | Clue absent 471/1037, present 454/993; direction +1. |
| Evaluation rate difference | fail | -0.0092644209073292 | 866 | Clue absent 430/870, present 420/866; direction +1. |
| Matched evaluation difference | fail | -0.010475340613287 | 1736 | Matched 1736/1736 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.010419155318415 | 866 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 471/1037, present 454/993; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.010419155318415. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24332. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24331

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24329](#phase-24329) · [Earlier phase 21331](../../question_series/browse/vision_erasure.md#phase-21331) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00040195027366055 | 977 | Ordinary brier. N=1825, baseline 0.2478807501, candidate 0.2482827003. |
| Ordinary midpoint, log loss | fail | -0.00081208633212337 | 977 | Ordinary log. N=1825, baseline 0.6889030378, candidate 0.6897151242. |
| Sphere midpoint, Brier loss | fail | -0.00040220460554666 | 977 | Sphere brier. N=1825, baseline 0.247880762, candidate 0.2482829666. |
| Sphere midpoint, log loss | fail | -0.00081260649093895 | 977 | Sphere log. N=1825, baseline 0.6889030621, candidate 0.6897156685. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1825, baseline 0.2478807501, candidate 0.2482827003. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [signed target contrast above the calibration median]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1825, baseline 0.6889030621, candidate 0.6897156685. Score -0.00081260649093895. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24332

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24330](#phase-24330) · [Earlier phase 21332](../../question_series/browse/vision_overlap.md#phase-21332) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00018798118619839 | 195 | Ordinary brier. N=1736, baseline 0.2510505154, candidate 0.2512384966. |
| Ordinary midpoint, log loss | fail | -0.00038166896125069 | 195 | Ordinary log. N=1736, baseline 0.6952589871, candidate 0.6956406561. |
| Sphere midpoint, Brier loss | fail | -0.00018889922784932 | 195 | Sphere brier. N=1736, baseline 0.2510505188, candidate 0.251239418. |
| Sphere midpoint, log loss | fail | -0.00038353557546456 | 195 | Sphere log. N=1736, baseline 0.6952589939, candidate 0.6956425295. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1736, baseline 0.2510505154, candidate 0.2512384966. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1736, baseline 0.6952589939, candidate 0.6956425295. Score -0.00038353557546456. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24333

First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21333](../../question_series/browse/vision_enrichment.md#phase-21333) · [Earlier phase 21333](../../question_series/browse/vision_enrichment.md#phase-21333) (four_pass) · Follow [24334](#phase-24334) / [24335](#phase-24335)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00016457748142479 | 708 | Cross-fitted calibration. N=4037, baseline 0.2500212525, candidate 0.249856675. |
| Evaluation Brier loss | fail | -0.00029752019809051 | 992 | Evaluation. N=3561, baseline 0.2498185136, candidate 0.2501160338. |
| Evaluation squared angular loss | fail | -0.00022946854461503 | 992 | Evaluation angular loss. N=3561, baseline 0.6163556812, candidate 0.6165851497. |
| Weakest evaluation block, Brier loss | fail | -0.00065962018980528 | 712 | Four block gains 0.0002299754, -0.0006596202, -0.0003903138, -0.0005806152. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2500212525, candidate 0.249856675. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a cue-side switch from the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0002299754, -0.0006596202, -0.0003903138, -0.0005806152. Score -0.00065962018980528. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24334 and 24335. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24334

First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24333](#phase-24333) · [Earlier phase 21334](../../question_series/browse/vision_compression.md#phase-21334) (mixed) · Follow [24336](#phase-24336)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.017197894830566 | 1014 | Clue absent 522/1019, present 502/1014; direction -1. |
| Evaluation rate difference | fail | -0.025863635571554 | 879 | Clue absent 436/879, present 477/914; direction -1. |
| Matched evaluation difference | fail | -0.025748344485945 | 1793 | Matched 1793/1793 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.027001291999313 | 879 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 522/1019, present 502/1014; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.027001291999313. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24336. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24335

First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24333](#phase-24333) · [Earlier phase 21335](../../question_series/browse/vision_sphere.md#phase-21335) (mixed) · Follow [24337](#phase-24337)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.054435483870968 | 992 | Clue absent 442/992, present 506/1012; direction +1. |
| Evaluation rate difference | fail | 0.016578467445209 | 875 | Clue absent 422/893, present 428/875; direction +1. |
| Matched evaluation difference | fail | 0.014430274328717 | 1768 | Matched 1768/1768 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.015435610302352 | 875 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 442/992, present 506/1012; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.015435610302352. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24337. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24336

First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24334](#phase-24334) · [Earlier phase 21336](../../question_series/browse/vision_erasure.md#phase-21336) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00019202606509364 | 1011 | Ordinary brier. N=1793, baseline 0.2500762826, candidate 0.2498842565. |
| Ordinary midpoint, log loss | pass | 0.00038408970791959 | 1011 | Ordinary log. N=1793, baseline 0.6932997589, candidate 0.6929156692. |
| Sphere midpoint, Brier loss | pass | 0.00019203479952604 | 1011 | Sphere brier. N=1793, baseline 0.2500762865, candidate 0.2498842517. |
| Sphere midpoint, log loss | pass | 0.00038410718252557 | 1011 | Sphere log. N=1793, baseline 0.6932997669, candidate 0.6929156597. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1793, baseline 0.2500762826, candidate 0.2498842565. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1793, baseline 0.6932997669, candidate 0.6929156597. Score 0.00038410718252557. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24337

First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24335](#phase-24335) · [Earlier phase 21337](../../question_series/browse/vision_overlap.md#phase-21337) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00011105184014376 | 992 | Ordinary brier. N=1768, baseline 0.2496531305, candidate 0.2495420786. |
| Ordinary midpoint, log loss | pass | 0.00022335934236783 | 992 | Ordinary log. N=1768, baseline 0.6924539947, candidate 0.6922306354. |
| Sphere midpoint, Brier loss | pass | 0.00011126017110225 | 992 | Sphere brier. N=1768, baseline 0.2496533493, candidate 0.2495420891. |
| Sphere midpoint, log loss | pass | 0.00022377875577639 | 992 | Sphere log. N=1768, baseline 0.6924544351, candidate 0.6922306563. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1768, baseline 0.2496531305, candidate 0.2495420786. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1768, baseline 0.6924544351, candidate 0.6922306563. Score 0.00022377875577639. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24338

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21338](../../question_series/browse/vision_enrichment.md#phase-21338) · [Earlier phase 21338](../../question_series/browse/vision_enrichment.md#phase-21338) (mixed) · Follow [24339](#phase-24339) / [24340](#phase-24340)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 7.2329443486618e-05 | 689 | Cross-fitted calibration. N=4037, baseline 0.2483113499, candidate 0.2482390205. |
| Evaluation Brier loss | pass | 0.00014755782764958 | 1001 | Evaluation. N=3561, baseline 0.2495257748, candidate 0.249378217. |
| Evaluation squared angular loss | pass | 0.00028306116267163 | 1001 | Evaluation angular loss. N=3561, baseline 0.614855451, candidate 0.6145723898. |
| Weakest evaluation block, Brier loss | fail | -0.00019263883954002 | 712 | Four block gains -0.0001926388, 0.0006412108, 0.0003606934, -0.0001633319. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2483113499, candidate 0.2482390205. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a rightward spatial cue]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0001926388, 0.0006412108, 0.0003606934, -0.0001633319. Score -0.00019263883954002. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24339 and 24340. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24339

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24338](#phase-24338) · [Earlier phase 21339](../../question_series/browse/vision_compression.md#phase-21339) (mixed) · Follow [24341](#phase-24341)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0068115697968143 | 1011 | Clue absent 456/1011, present 454/1022; direction -1. |
| Evaluation rate difference | fail | 0.035005575801024 | 881 | Clue absent 446/912, present 400/881; direction -1. |
| Matched evaluation difference | fail | 0.036142095293213 | 1793 | Matched 1793/1793 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.033870502021228 | 881 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 456/1011, present 454/1022; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.033870502021228. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24341. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24340

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24338](#phase-24338) · [Earlier phase 21340](../../question_series/browse/vision_sphere.md#phase-21340) (mixed) · Follow [24342](#phase-24342)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.027863462559375 | 1001 | Clue absent 447/1003, present 474/1001; direction +1. |
| Evaluation rate difference | fail | 0.026754209142045 | 873 | Clue absent 399/873, present 433/895; direction +1. |
| Matched evaluation difference | fail | 0.030188350150268 | 1768 | Matched 1768/1768 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.025608733769766 | 873 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 447/1003, present 474/1001; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.025608733769766. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24342. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24341

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24339](#phase-24339) · [Earlier phase 21341](../../question_series/browse/vision_erasure.md#phase-21341) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -5.8355534104548e-05 | 1011 | Ordinary brier. N=1793, baseline 0.2497329823, candidate 0.2497913378. |
| Ordinary midpoint, log loss | fail | -0.00011794472385795 | 1011 | Ordinary log. N=1793, baseline 0.6926204746, candidate 0.6927384193. |
| Sphere midpoint, Brier loss | fail | -5.8340842185367e-05 | 1011 | Sphere brier. N=1793, baseline 0.249732997, candidate 0.2497913378. |
| Sphere midpoint, log loss | fail | -0.00011791502843139 | 1011 | Sphere log. N=1793, baseline 0.6926205044, candidate 0.6927384194. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1793, baseline 0.2497329823, candidate 0.2497913378. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1793, baseline 0.6926205044, candidate 0.6927384194. Score -0.00011791502843139. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24342

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24340](#phase-24340) · [Earlier phase 21342](../../question_series/browse/vision_overlap.md#phase-21342) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 7.9389044080835e-05 | 992 | Ordinary brier. N=1768, baseline 0.2491156689, candidate 0.2490362798. |
| Ordinary midpoint, log loss | pass | 0.00015983856601931 | 992 | Ordinary log. N=1768, baseline 0.6913773285, candidate 0.6912174899. |
| Sphere midpoint, Brier loss | pass | 7.9397217243177e-05 | 992 | Sphere brier. N=1768, baseline 0.2491157458, candidate 0.2490363486. |
| Sphere midpoint, log loss | pass | 0.00015985522048445 | 992 | Sphere log. N=1768, baseline 0.6913774832, candidate 0.691217628. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1768, baseline 0.2491156689, candidate 0.2490362798. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1768, baseline 0.6913774832, candidate 0.691217628. Score 0.00015985522048445. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24343

First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21343](../../question_series/browse/vision_enrichment.md#phase-21343) · [Earlier phase 21343](../../question_series/browse/vision_enrichment.md#phase-21343) (four_fail) · Follow [24344](#phase-24344) / [24345](#phase-24345)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00066129507635287 | 650 | Cross-fitted calibration. N=4037, baseline 0.2501943534, candidate 0.2495330583. |
| Evaluation Brier loss | fail | -0.00042955320961119 | 968 | Evaluation. N=3561, baseline 0.2498909825, candidate 0.2503205357. |
| Evaluation squared angular loss | fail | -0.00018737047025208 | 968 | Evaluation angular loss. N=3561, baseline 0.6165628648, candidate 0.6167502353. |
| Weakest evaluation block, Brier loss | fail | -0.0021784927417454 | 712 | Four block gains -0.001427732, -0.002178493, -0.0002615664, 0.002643683. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2501943534, candidate 0.2495330583. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001427732, -0.002178493, -0.0002615664, 0.002643683. Score -0.0021784927417454. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24344 and 24345. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24344

First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24343](#phase-24343) · [Earlier phase 21344](../../question_series/browse/vision_compression.md#phase-21344) (mixed) · Follow [24346](#phase-24346)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.018611537256066 | 968 | Clue absent 474/968, present 472/1002; direction -1. |
| Evaluation rate difference | fail | 0.024992891952693 | 892 | Clue absent 442/892, present 423/899; direction -1. |
| Matched evaluation difference | fail | 0.024132727210659 | 1791 | Matched 1791/1791 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.023871815719509 | 892 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 474/968, present 472/1002; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.023871815719509. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24346. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24345

First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24343](#phase-24343) · [Earlier phase 21345](../../question_series/browse/vision_sphere.md#phase-21345) (mixed) · Follow [24347](#phase-24347)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.08096922174914 | 1013 | Clue absent 565/1054, present 461/1013; direction -1. |
| Evaluation rate difference | fail | 0.015753138689673 | 881 | Clue absent 458/889, present 440/881; direction -1. |
| Matched evaluation difference | fail | 0.016392630849266 | 1770 | Matched 1770/1770 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.014618064909877 | 881 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 565/1054, present 461/1013; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.014618064909877. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24347. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24346

First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24344](#phase-24344) · [Earlier phase 21346](../../question_series/browse/vision_erasure.md#phase-21346) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 8.3700381457802e-05 | 202 | Ordinary brier. N=1791, baseline 0.2496226639, candidate 0.2495389636. |
| Ordinary midpoint, log loss | pass | 0.00016816309716639 | 202 | Ordinary log. N=1791, baseline 0.6923921362, candidate 0.6922239731. |
| Sphere midpoint, Brier loss | pass | 8.3854641325043e-05 | 202 | Sphere brier. N=1791, baseline 0.2496226658, candidate 0.2495388112. |
| Sphere midpoint, log loss | pass | 0.00016847329757186 | 202 | Sphere log. N=1791, baseline 0.6923921399, candidate 0.6922236666. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1791, baseline 0.2496226639, candidate 0.2495389636. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1791, baseline 0.6923921399, candidate 0.6922236666. Score 0.00016847329757186. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24347

First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24345](#phase-24345) · [Earlier phase 21347](../../question_series/browse/vision_overlap.md#phase-21347) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00011385799318236 | 189 | Ordinary brier. N=1770, baseline 0.2501636744, candidate 0.2502775324. |
| Ordinary midpoint, log loss | fail | -0.0002274422494003 | 189 | Ordinary log. N=1770, baseline 0.6934751628, candidate 0.693702605. |
| Sphere midpoint, Brier loss | fail | -0.00011355890630388 | 189 | Sphere brier. N=1770, baseline 0.2501641757, candidate 0.2502777346. |
| Sphere midpoint, log loss | fail | -0.00022684249679705 | 189 | Sphere log. N=1770, baseline 0.6934761676, candidate 0.6937030101. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1770, baseline 0.2501636744, candidate 0.2502775324. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1770, baseline 0.6934761676, candidate 0.6937030101. Score -0.00022684249679705. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24348

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21348](../../question_series/browse/vision_enrichment.md#phase-21348) · [Earlier phase 21348](../../question_series/browse/vision_enrichment.md#phase-21348) (mixed) · Follow [24349](#phase-24349) / [24350](#phase-24350)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 1.7845939401795e-05 | 650 | Cross-fitted calibration. N=4037, baseline 0.2480747126, candidate 0.2480568667. |
| Evaluation Brier loss | fail | -0.00051593102293873 | 968 | Evaluation. N=3561, baseline 0.2494848075, candidate 0.2500007385. |
| Evaluation squared angular loss | fail | -0.00064648136459466 | 968 | Evaluation angular loss. N=3561, baseline 0.61480961, candidate 0.6154560914. |
| Weakest evaluation block, Brier loss | fail | -0.0013723171529544 | 712 | Four block gains 0.0001345605, -0.0001076452, -0.001372317, -0.0006705958. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2480747126, candidate 0.2480568667. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0001345605, -0.0001076452, -0.001372317, -0.0006705958. Score -0.0013723171529544. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24349 and 24350. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24349

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24348](#phase-24348) · [Earlier phase 21349](../../question_series/browse/vision_compression.md#phase-21349) (mixed) · Follow [24351](#phase-24351)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.033111463024364 | 968 | Clue absent 422/968, present 470/1002; direction +1. |
| Evaluation rate difference | fail | -0.011505060430872 | 892 | Clue absent 426/892, present 419/899; direction +1. |
| Matched evaluation difference | fail | -0.009477550279527 | 1791 | Matched 1791/1791 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.012626136664056 | 892 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 422/968, present 470/1002; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.012626136664056. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24351. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24350

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24348](#phase-24348) · [Earlier phase 21350](../../question_series/browse/vision_sphere.md#phase-21350) (mixed) · Follow [24352](#phase-24352)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.033273329074967 | 1013 | Clue absent 496/1054, present 443/1013; direction -1. |
| Evaluation rate difference | fail | -0.016683924725073 | 881 | Clue absent 411/889, present 422/881; direction -1. |
| Matched evaluation difference | fail | -0.016474173469245 | 1770 | Matched 1770/1770 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.017818998504869 | 881 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 496/1054, present 443/1013; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.017818998504869. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24352. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24351

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24349](#phase-24349) · [Earlier phase 21351](../../question_series/browse/vision_erasure.md#phase-21351) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00020529011757764 | 202 | Ordinary brier. N=1791, baseline 0.2497327382, candidate 0.2495274481. |
| Ordinary midpoint, log loss | pass | 0.00041535461000941 | 202 | Ordinary log. N=1791, baseline 0.6926207865, candidate 0.6922054319. |
| Sphere midpoint, Brier loss | pass | 0.00020558529129946 | 202 | Sphere brier. N=1791, baseline 0.2497330274, candidate 0.2495274421. |
| Sphere midpoint, log loss | pass | 0.00041595198071043 | 202 | Sphere log. N=1791, baseline 0.6926213718, candidate 0.6922054198. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1791, baseline 0.2497327382, candidate 0.2495274481. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1791, baseline 0.6926213718, candidate 0.6922054198. Score 0.00041595198071043. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24352

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24350](#phase-24350) · [Earlier phase 21352](../../question_series/browse/vision_overlap.md#phase-21352) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00020335935600302 | 1013 | Ordinary brier. N=1770, baseline 0.2496146639, candidate 0.2494113046. |
| Ordinary midpoint, log loss | pass | 0.00041105596700475 | 1013 | Ordinary log. N=1770, baseline 0.6923835022, candidate 0.6919724462. |
| Sphere midpoint, Brier loss | pass | 0.00020361625178866 | 1013 | Sphere brier. N=1770, baseline 0.2496149225, candidate 0.2494113062. |
| Sphere midpoint, log loss | pass | 0.00041157587932961 | 1013 | Sphere log. N=1770, baseline 0.6923840254, candidate 0.6919724496. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1770, baseline 0.2496146639, candidate 0.2494113046. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1770, baseline 0.6923840254, candidate 0.6919724496. Score 0.00041157587932961. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24353

First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21353](../../question_series/browse/vision_enrichment.md#phase-21353) · [Earlier phase 21353](../../question_series/browse/vision_enrichment.md#phase-21353) (four_fail) · Follow [24354](#phase-24354) / [24355](#phase-24355)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00042316409348558 | 598 | Cross-fitted calibration. N=4037, baseline 0.2505152146, candidate 0.2500920505. |
| Evaluation Brier loss | fail | -0.00014776770402919 | 983 | Evaluation. N=3561, baseline 0.2496996318, candidate 0.2498473995. |
| Evaluation squared angular loss | pass | 0.00020671827886698 | 983 | Evaluation angular loss. N=3561, baseline 0.6162423203, candidate 0.616035602. |
| Weakest evaluation block, Brier loss | fail | -0.0012666849186712 | 712 | Four block gains -0.001266685, -0.0004087581, -0.0006589955, 0.002553083. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2505152146, candidate 0.2500920505. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001266685, -0.0004087581, -0.0006589955, 0.002553083. Score -0.0012666849186712. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24354 and 24355. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 24354

First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24353](#phase-24353) · [Earlier phase 21354](../../question_series/browse/vision_compression.md#phase-21354) (mixed) · Follow [24356](#phase-24356)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.028742111825979 | 1015 | Clue absent 512/1039, present 471/1015; direction -1. |
| Evaluation rate difference | fail | 0.012602820211516 | 920 | Clue absent 445/925, present 431/920; direction -1. |
| Matched evaluation difference | fail | 0.012164783674572 | 1845 | Matched 1845/1845 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.011515863689777 | 920 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 512/1039, present 471/1015; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.011515863689777. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24356. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24355

First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24353](#phase-24353) · [Earlier phase 21355](../../question_series/browse/vision_sphere.md#phase-21355) (mixed) · Follow [24357](#phase-24357)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.074113936927772 | 983 | Clue absent 527/983, present 462/1000; direction -1. |
| Evaluation rate difference | fail | 0.029216474679418 | 856 | Clue absent 455/856, present 432/860; direction -1. |
| Matched evaluation difference | fail | 0.02818981185883 | 1716 | Matched 1716/1716 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.028048250380352 | 856 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 527/983, present 462/1000; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.028048250380352. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24357. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24356

First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24354](#phase-24354) · [Earlier phase 21356](../../question_series/browse/vision_erasure.md#phase-21356) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00026959517408529 | 1013 | Ordinary brier. N=1845, baseline 0.2493397925, candidate 0.2496093876. |
| Ordinary midpoint, log loss | fail | -0.00054022970307366 | 1013 | Ordinary log. N=1845, baseline 0.6918260725, candidate 0.6923663022. |
| Sphere midpoint, Brier loss | fail | -0.00026963056265283 | 1013 | Sphere brier. N=1845, baseline 0.2493397772, candidate 0.2496094077. |
| Sphere midpoint, log loss | fail | -0.00054030087300438 | 1013 | Sphere log. N=1845, baseline 0.6918260418, candidate 0.6923663427. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1845, baseline 0.2493397925, candidate 0.2496093876. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1845, baseline 0.6918260418, candidate 0.6923663427. Score -0.00054030087300438. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24357

First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24355](#phase-24355) · [Earlier phase 21357](../../question_series/browse/vision_overlap.md#phase-21357) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00022653949693929 | 982 | Ordinary brier. N=1716, baseline 0.2498418122, candidate 0.2500683517. |
| Ordinary midpoint, log loss | fail | -0.00045301275905685 | 982 | Ordinary log. N=1716, baseline 0.6928308891, candidate 0.6932839018. |
| Sphere midpoint, Brier loss | fail | -0.00022642741988632 | 982 | Sphere brier. N=1716, baseline 0.249841932, candidate 0.2500683595. |
| Sphere midpoint, log loss | fail | -0.00045278812758109 | 982 | Sphere log. N=1716, baseline 0.6928311292, candidate 0.6932839173. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1716, baseline 0.2498418122, candidate 0.2500683517. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1716, baseline 0.6928311292, candidate 0.6932839173. Score -0.00045278812758109. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24358

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21358](../../question_series/browse/vision_enrichment.md#phase-21358) · [Earlier phase 21358](../../question_series/browse/vision_enrichment.md#phase-21358) (four_pass) · Follow [24359](#phase-24359) / [24360](#phase-24360)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -6.2159484201185e-05 | 604 | Cross-fitted calibration. N=4037, baseline 0.2480934757, candidate 0.2481556352. |
| Evaluation Brier loss | pass | 4.6470295135492e-05 | 957 | Evaluation. N=3561, baseline 0.2494799283, candidate 0.249433458. |
| Evaluation squared angular loss | pass | 0.00010474842400021 | 957 | Evaluation angular loss. N=3561, baseline 0.614803582, candidate 0.6146988336. |
| Weakest evaluation block, Brier loss | fail | -0.00022502233770427 | 712 | Four block gains -0.0002250223, 0.0001757353, 0.0002979754, -4.559301e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2480934757, candidate 0.2481556352. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a cue-side switch from the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0002250223, 0.0001757353, 0.0002979754, -4.559301e-05. Score -0.00022502233770427. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24359 and 24360. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 24359

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24358](#phase-24358) · [Earlier phase 21359](../../question_series/browse/vision_compression.md#phase-21359) (mixed) · Follow [24361](#phase-24361)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.01023339658444 | 1000 | Clue absent 473/1054, present 459/1000; direction +1. |
| Evaluation rate difference | fail | 0.042152505364693 | 914 | Clue absent 417/914, present 464/931; direction +1. |
| Matched evaluation difference | fail | 0.041362134518317 | 1845 | Matched 1845/1845 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.041058413460973 | 914 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 473/1054, present 459/1000; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.041058413460973. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24361. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24360

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24358](#phase-24358) · [Earlier phase 21360](../../question_series/browse/vision_sphere.md#phase-21360) (mixed) · Follow [24362](#phase-24362)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.017892170342261 | 957 | Clue absent 425/957, present 474/1026; direction +1. |
| Evaluation rate difference | fail | -0.0034965034965035 | 858 | Clue absent 400/858, present 397/858; direction +1. |
| Matched evaluation difference | fail | -0.0044021021667548 | 1716 | Matched 1716/1716 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0046620046620047 | 858 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 425/957, present 474/1026; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0046620046620047. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24362. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24361

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24359](#phase-24359) · [Earlier phase 21361](../../question_series/browse/vision_erasure.md#phase-21361) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -8.0116728207735e-05 | 1000 | Ordinary brier. N=1845, baseline 0.2499513825, candidate 0.2500314993. |
| Ordinary midpoint, log loss | fail | -0.00016188996941391 | 1000 | Ordinary log. N=1845, baseline 0.6930546978, candidate 0.6932165878. |
| Sphere midpoint, Brier loss | fail | -8.0186714956909e-05 | 1000 | Sphere brier. N=1845, baseline 0.2499514113, candidate 0.2500315981. |
| Sphere midpoint, log loss | fail | -0.00016203125011671 | 1000 | Sphere log. N=1845, baseline 0.6930547559, candidate 0.6932167871. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1845, baseline 0.2499513825, candidate 0.2500314993. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1845, baseline 0.6930547559, candidate 0.6932167871. Score -0.00016203125011671. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24362

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24360](#phase-24360) · [Earlier phase 21362](../../question_series/browse/vision_overlap.md#phase-21362) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 5.8433159882715e-05 | 957 | Ordinary brier. N=1716, baseline 0.2488977972, candidate 0.248839364. |
| Ordinary midpoint, log loss | pass | 0.00011806438193118 | 957 | Ordinary log. N=1716, baseline 0.690943328, candidate 0.6908252636. |
| Sphere midpoint, Brier loss | pass | 5.8478516366728e-05 | 957 | Sphere brier. N=1716, baseline 0.2488978435, candidate 0.248839365. |
| Sphere midpoint, log loss | pass | 0.00011815600763088 | 957 | Sphere log. N=1716, baseline 0.6909434217, candidate 0.6908252657. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1716, baseline 0.2488977972, candidate 0.248839364. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the second target orientation code]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1716, baseline 0.6909434217, candidate 0.6908252657. Score 0.00011815600763088. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24363

First-person visual reports · an explicit seen report · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21363](../../question_series/browse/vision_enrichment.md#phase-21363) · [Earlier phase 21363](../../question_series/browse/vision_enrichment.md#phase-21363) (four_fail) · Follow [24364](#phase-24364) / [24365](#phase-24365)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00074018355104197 | 707 | Cross-fitted calibration. N=4037, baseline 0.2501973335, candidate 0.24945715. |
| Evaluation Brier loss | fail | -0.00056139465652233 | 987 | Evaluation. N=3561, baseline 0.2499901378, candidate 0.2505515325. |
| Evaluation squared angular loss | fail | -0.00031123592911353 | 987 | Evaluation angular loss. N=3561, baseline 0.6167261663, candidate 0.6170374022. |
| Weakest evaluation block, Brier loss | fail | -0.0022268651358298 | 712 | Four block gains -0.00119906, -0.002226865, -0.001006931, 0.002776845. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2501973335, candidate 0.24945715. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.00119906, -0.002226865, -0.001006931, 0.002776845. Score -0.0022268651358298. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24364 and 24365. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24364

First-person visual reports · an explicit seen report · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24363](#phase-24363) · [Earlier phase 21364](../../question_series/browse/vision_compression.md#phase-21364) (mixed) · Follow [24366](#phase-24366)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.087749921461553 | 987 | Clue absent 526/1003, present 431/987; direction -1. |
| Evaluation rate difference | fail | 0.015455842714444 | 875 | Clue absent 435/875, present 434/901; direction -1. |
| Matched evaluation difference | fail | 0.015123715541292 | 1776 | Matched 1776/1776 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.014312985571587 | 875 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 526/1003, present 431/987; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.014312985571587. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24366. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24365

First-person visual reports · an explicit seen report · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24363](#phase-24363) · [Earlier phase 21365](../../question_series/browse/vision_sphere.md#phase-21365) (mixed) · Follow [24367](#phase-24367)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.015107891692092 | 1019 | Clue absent 513/1019, present 502/1028; direction -1. |
| Evaluation rate difference | fail | 0.02519042560405 | 879 | Clue absent 465/906, present 429/879; direction -1. |
| Matched evaluation difference | fail | 0.025796847070045 | 1785 | Matched 1785/1785 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.024052769176292 | 879 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 513/1019, present 502/1028; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.024052769176292. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24367. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24366

First-person visual reports · an explicit seen report · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24364](#phase-24364) · [Earlier phase 21366](../../question_series/browse/vision_erasure.md#phase-21366) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00013912141270586 | 987 | Ordinary brier. N=1776, baseline 0.2501059314, candidate 0.24996681. |
| Ordinary midpoint, log loss | pass | 0.00028045953149569 | 987 | Ordinary log. N=1776, baseline 0.693361429, candidate 0.6930809695. |
| Sphere midpoint, Brier loss | pass | 0.0001400746450039 | 987 | Sphere brier. N=1776, baseline 0.2501068854, candidate 0.2499668107. |
| Sphere midpoint, log loss | pass | 0.00028237884590854 | 987 | Sphere log. N=1776, baseline 0.6933633498, candidate 0.693080971. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1776, baseline 0.2501059314, candidate 0.24996681. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1776, baseline 0.6933633498, candidate 0.693080971. Score 0.00028237884590854. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24367

First-person visual reports · an explicit seen report · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24365](#phase-24365) · [Earlier phase 21367](../../question_series/browse/vision_overlap.md#phase-21367) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00023690807429416 | 993 | Ordinary brier. N=1785, baseline 0.2499426669, candidate 0.2497057588. |
| Ordinary midpoint, log loss | pass | 0.0004738922734675 | 993 | Ordinary log. N=1785, baseline 0.6930325065, candidate 0.6925586142. |
| Sphere midpoint, Brier loss | pass | 0.00023694230808585 | 993 | Sphere brier. N=1785, baseline 0.2499426661, candidate 0.2497057238. |
| Sphere midpoint, log loss | pass | 0.00047396077245154 | 993 | Sphere log. N=1785, baseline 0.693032505, candidate 0.6925585442. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1785, baseline 0.2499426669, candidate 0.2497057588. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [signed target contrast above the calibration median]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1785, baseline 0.693032505, candidate 0.6925585442. Score 0.00047396077245154. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24368

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21368](../../question_series/browse/vision_enrichment.md#phase-21368) · [Earlier phase 21368](../../question_series/browse/vision_enrichment.md#phase-21368) (four_fail) · Follow [24369](#phase-24369) / [24370](#phase-24370)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -9.9794669409292e-05 | 697 | Cross-fitted calibration. N=4037, baseline 0.2480027232, candidate 0.2481025179. |
| Evaluation Brier loss | fail | -3.4553159929146e-05 | 990 | Evaluation. N=3561, baseline 0.2494007905, candidate 0.2494353437. |
| Evaluation squared angular loss | fail | -3.7942910165567e-05 | 990 | Evaluation angular loss. N=3561, baseline 0.6146444877, candidate 0.6146824307. |
| Weakest evaluation block, Brier loss | fail | -0.00022124953712171 | 712 | Four block gains -0.0001066823, 4.426347e-05, -0.0002212495, 0.0002644185. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2480027232, candidate 0.2481025179. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a rightward spatial cue]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0001066823, 4.426347e-05, -0.0002212495, 0.0002644185. Score -0.00022124953712171. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24369 and 24370. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24369

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24368](#phase-24368) · [Earlier phase 21369](../../question_series/browse/vision_compression.md#phase-21369) (mixed) · Follow [24371](#phase-24371)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.01159595959596 | 990 | Clue absent 436/990, present 452/1000; direction +1. |
| Evaluation rate difference | fail | 0.023046436565863 | 881 | Clue absent 403/895, present 417/881; direction +1. |
| Matched evaluation difference | fail | 0.022357746682472 | 1776 | Matched 1776/1776 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.021911362786067 | 881 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 436/990, present 452/1000; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.021911362786067. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24371. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24370

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24368](#phase-24368) · [Earlier phase 21370](../../question_series/browse/vision_sphere.md#phase-21370) (mixed) · Follow [24372](#phase-24372)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0092434552174976 | 1023 | Clue absent 467/1024, present 476/1023; direction +1. |
| Evaluation rate difference | fail | -0.031824744209403 | 890 | Clue absent 442/890, present 416/895; direction +1. |
| Matched evaluation difference | fail | -0.0280143266796 | 1785 | Matched 1785/1785 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.032948339715021 | 890 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 467/1024, present 476/1023; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.032948339715021. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24372. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24371

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24369](#phase-24369) · [Earlier phase 21371](../../question_series/browse/vision_erasure.md#phase-21371) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -2.9911807221089e-05 | 964 | Ordinary brier. N=1776, baseline 0.2487152067, candidate 0.2487451185. |
| Ordinary midpoint, log loss | fail | -6.0491749952707e-05 | 964 | Ordinary log. N=1776, baseline 0.6905780683, candidate 0.6906385601. |
| Sphere midpoint, Brier loss | fail | -2.9904378860496e-05 | 964 | Sphere brier. N=1776, baseline 0.248715234, candidate 0.2487451384. |
| Sphere midpoint, log loss | fail | -6.0476740717075e-05 | 964 | Sphere log. N=1776, baseline 0.6905781237, candidate 0.6906386004. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1776, baseline 0.2487152067, candidate 0.2487451185. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [signed target contrast above the calibration median]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1776, baseline 0.6905781237, candidate 0.6906386004. Score -6.0476740717075e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24372

First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24370](#phase-24370) · [Earlier phase 21372](../../question_series/browse/vision_overlap.md#phase-21372) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00013290912593139 | 1019 | Ordinary brier. N=1785, baseline 0.2501037095, candidate 0.2499708004. |
| Ordinary midpoint, log loss | pass | 0.00026741574026212 | 1019 | Ordinary log. N=1785, baseline 0.6933589439, candidate 0.6930915282. |
| Sphere midpoint, Brier loss | pass | 0.00013289645612255 | 1019 | Sphere brier. N=1785, baseline 0.2501037271, candidate 0.2499708306. |
| Sphere midpoint, log loss | pass | 0.00026739028208433 | 1019 | Sphere log. N=1785, baseline 0.6933589793, candidate 0.693091589. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1785, baseline 0.2501037095, candidate 0.2499708004. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the second target orientation code]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1785, baseline 0.6933589793, candidate 0.693091589. Score 0.00026739028208433. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
