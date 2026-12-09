# First-person visual reports · question trees

Each numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.

## Phase 24123

First-person visual reports · an explicit seen report · both [the second target orientation code] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21123](../../question_series/browse/vision_enrichment.md#phase-21123) · [Earlier phase 21123](../../question_series/browse/vision_enrichment.md#phase-21123) (mixed) · Follow [24124](#phase-24124) / [24125](#phase-24125)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00032606072436203 | 67 | Cross-fitted calibration. N=4037, baseline 0.2502018659, candidate 0.2498758052. |
| Evaluation Brier loss | fail | -0.00089322594164271 | 95 | Evaluation. N=3561, baseline 0.2500738018, candidate 0.2509670277. |
| Evaluation squared angular loss | fail | -0.0011861708087574 | 95 | Evaluation angular loss. N=3561, baseline 0.6168805379, candidate 0.6180667087. |
| Weakest evaluation block, Brier loss | fail | -0.0014137721292784 | 95 | Four block gains -0.0005889173, -0.001413772, -0.0006419883, -0.001177383. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [the second target orientation code] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2502018659, candidate 0.2498758052. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a target present on the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0005889173, -0.001413772, -0.0006419883, -0.001177383. Score -0.0014137721292784. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24124 and 24125. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24124

First-person visual reports · an explicit seen report · both [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24123](#phase-24123) · [Earlier phase 21124](../../question_series/browse/vision_compression.md#phase-21124) (mixed) · Follow [24126](#phase-24126)

**Conclusion** · Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | pass | 0.13559767096701 | 95 | Clue absent 34/95, present 455/922; direction +1. |
| Evaluation rate difference | fail | -0.084171639670361 | 90 | Clue absent 52/90, present 386/782; direction +1. |
| Matched evaluation difference | fail | -0.087028732667678 | 872 | Matched 872/872 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.095282750781472 | 90 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration rate difference. Failed — Evaluation rate difference, Matched evaluation difference, Worst single label flip. Calibration rate difference. Clue absent 34/95, present 455/922; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction +1. Next branch: add. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.095282750781472. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24126. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24125

First-person visual reports · an explicit seen report · both [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24123](#phase-24123) · [Earlier phase 21125](../../question_series/browse/vision_sphere.md#phase-21125) (mixed) · Follow [24127](#phase-24127)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0088155335952693 | 296 | Clue absent 143/296, present 1340/2724; direction +1. |
| Evaluation rate difference | fail | 0.036924420161114 | 272 | Clue absent 125/272, present 1200/2417; direction +1. |
| Matched evaluation difference | fail | 0.03609471574663 | 2689 | Matched 2689/2689 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.033247949572878 | 272 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 143/296, present 1340/2724; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.033247949572878. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24127. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24126

First-person visual reports · an explicit seen report · both [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24124](#phase-24124) · [Earlier phase 21126](../../question_series/browse/vision_erasure.md#phase-21126) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.000174047649113 | 46 | Ordinary brier. N=872, baseline 0.251941838, candidate 0.2517677904. |
| Ordinary midpoint, log loss | pass | 0.00030141044599197 | 46 | Ordinary log. N=872, baseline 0.6970701693, candidate 0.6967687589. |
| Sphere midpoint, Brier loss | pass | 0.00013981827635806 | 46 | Sphere brier. N=872, baseline 0.2519618079, candidate 0.2518219896. |
| Sphere midpoint, log loss | pass | 0.00022790933600303 | 46 | Sphere log. N=872, baseline 0.697111163, candidate 0.6968832536. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=872, baseline 0.251941838, candidate 0.2517677904. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Add using fourth clue [a rightward spatial cue]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=872, baseline 0.697111163, candidate 0.6968832536. Score 0.00022790933600303. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24127

First-person visual reports · an explicit seen report · both [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24125](#phase-24125) · [Earlier phase 21127](../../question_series/browse/vision_overlap.md#phase-21127) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -5.57685913809e-05 | 296 | Ordinary brier. N=2689, baseline 0.2499226213, candidate 0.2499783899. |
| Ordinary midpoint, log loss | fail | -0.00011159315689702 | 296 | Ordinary log. N=2689, baseline 0.6929923961, candidate 0.6931039892. |
| Sphere midpoint, Brier loss | fail | -5.577737201648e-05 | 296 | Sphere brier. N=2689, baseline 0.2499226191, candidate 0.2499783965. |
| Sphere midpoint, log loss | fail | -0.00011161073396693 | 296 | Sphere log. N=2689, baseline 0.6929923917, candidate 0.6931040024. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2689, baseline 0.2499226213, candidate 0.2499783899. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2689, baseline 0.6929923917, candidate 0.6931040024. Score -0.00011161073396693. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24128

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21128](../../question_series/browse/vision_enrichment.md#phase-21128) · [Earlier phase 21128](../../question_series/browse/vision_enrichment.md#phase-21128) (four_pass) · Follow [24129](#phase-24129) / [24130](#phase-24130)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 2.0155511820719e-05 | 67 | Cross-fitted calibration. N=4037, baseline 0.2480193847, candidate 0.2479992292. |
| Evaluation Brier loss | fail | -0.00035699272923645 | 95 | Evaluation. N=3561, baseline 0.2493413621, candidate 0.2496983548. |
| Evaluation squared angular loss | fail | -0.00045430082832543 | 95 | Evaluation angular loss. N=3561, baseline 0.6145666201, candidate 0.6150209209. |
| Weakest evaluation block, Brier loss | fail | -0.00066308709004803 | 95 | Four block gains -0.0006630871, -0.0005770351, -0.0002694266, 0.0002045955. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2480193847, candidate 0.2479992292. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a target present on the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0006630871, -0.0005770351, -0.0002694266, 0.0002045955. Score -0.00066308709004803. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24129 and 24130. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24129

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24128](#phase-24128) · [Earlier phase 21129](../../question_series/browse/vision_compression.md#phase-21129) (mixed) · Follow [24131](#phase-24131)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.091768466719945 | 95 | Clue absent 36/95, present 434/922; direction +1. |
| Evaluation rate difference | fail | -0.035890878090367 | 90 | Clue absent 48/90, present 389/782; direction +1. |
| Matched evaluation difference | fail | -0.034593180840645 | 872 | Matched 872/872 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.047001989201478 | 90 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 36/95, present 434/922; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.047001989201478. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24131. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24130

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24128](#phase-24128) · [Earlier phase 21130](../../question_series/browse/vision_sphere.md#phase-21130) (mixed) · Follow [24132](#phase-24132)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0097531452157003 | 296 | Clue absent 136/296, present 1225/2724; direction -1. |
| Evaluation rate difference | fail | -0.0021705931027769 | 272 | Clue absent 125/272, present 1116/2417; direction -1. |
| Matched evaluation difference | fail | -0.0026836929037003 | 2689 | Matched 2689/2689 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0058470636910122 | 272 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 136/296, present 1225/2724; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a target present on the previous trial], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0058470636910122. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24132. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24131

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24129](#phase-24129) · [Earlier phase 21131](../../question_series/browse/vision_erasure.md#phase-21131) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00064618051264309 | 95 | Ordinary brier. N=872, baseline 0.252037953, candidate 0.2513917725. |
| Ordinary midpoint, log loss | pass | 0.0013142985666504 | 95 | Ordinary log. N=872, baseline 0.6972524822, candidate 0.6959381836. |
| Sphere midpoint, Brier loss | pass | 0.0006524905078697 | 95 | Sphere brier. N=872, baseline 0.2520443481, candidate 0.2513918576. |
| Sphere midpoint, log loss | pass | 0.0013272417150099 | 95 | Sphere log. N=872, baseline 0.6972655964, candidate 0.6959383547. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=872, baseline 0.252037953, candidate 0.2513917725. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [signed target contrast above the calibration median]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=872, baseline 0.6972655964, candidate 0.6959383547. Score 0.0013272417150099. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24132

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24130](#phase-24130) · [Earlier phase 21132](../../question_series/browse/vision_overlap.md#phase-21132) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -3.2916029891084e-05 | 296 | Ordinary brier. N=2689, baseline 0.2486395046, candidate 0.2486724206. |
| Ordinary midpoint, log loss | fail | -6.6519766874551e-05 | 296 | Ordinary log. N=2689, baseline 0.6904253239, candidate 0.6904918437. |
| Sphere midpoint, Brier loss | fail | -3.2927197462451e-05 | 296 | Sphere brier. N=2689, baseline 0.2486395067, candidate 0.2486724339. |
| Sphere midpoint, log loss | fail | -6.6542348855281e-05 | 296 | Sphere log. N=2689, baseline 0.6904253281, candidate 0.6904918704. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2689, baseline 0.2486395046, candidate 0.2486724206. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [a target present on the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2689, baseline 0.6904253281, candidate 0.6904918704. Score -6.6542348855281e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24133

First-person visual reports · an explicit seen report · both [the second target orientation code] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21133](../../question_series/browse/vision_enrichment.md#phase-21133) · [Earlier phase 21133](../../question_series/browse/vision_enrichment.md#phase-21133) (four_fail) · Follow [24134](#phase-24134) / [24135](#phase-24135)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 2.7161118490021e-05 | 638 | Cross-fitted calibration. N=4037, baseline 0.2499624964, candidate 0.2499353353. |
| Evaluation Brier loss | pass | 0.00024566248376706 | 905 | Evaluation. N=3561, baseline 0.2499101942, candidate 0.2496645317. |
| Evaluation squared angular loss | pass | 0.00050839906277811 | 905 | Evaluation angular loss. N=3561, baseline 0.6164701618, candidate 0.6159617627. |
| Weakest evaluation block, Brier loss | fail | -0.0005418960732918 | 712 | Four block gains 0.0005235715, -0.0005418961, 0.0006063363, 0.0001188478. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [the second target orientation code] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2499624964, candidate 0.2499353353. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a rightward spatial cue]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains 0.0005235715, -0.0005418961, 0.0006063363, 0.0001188478. Score -0.0005418960732918. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24134 and 24135. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24134

First-person visual reports · an explicit seen report · both [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24133](#phase-24133) · [Earlier phase 21134](../../question_series/browse/vision_compression.md#phase-21134) (mixed) · Follow [24136](#phase-24136)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.028532355998031 | 905 | Clue absent 438/905, present 414/909; direction -1. |
| Evaluation rate difference | fail | 0.048404028940275 | 795 | Clue absent 404/798, present 364/795; direction -1. |
| Matched evaluation difference | fail | 0.050481674497168 | 1593 | Matched 1593/1593 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.047146167305055 | 795 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 438/905, present 414/909; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.047146167305055. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24136. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24135

First-person visual reports · an explicit seen report · both [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24133](#phase-24133) · [Earlier phase 21135](../../question_series/browse/vision_sphere.md#phase-21135) (mixed) · Follow [24137](#phase-24137)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.030122403122486 | 1109 | Clue absent 542/1109, present 578/1114; direction +1. |
| Evaluation rate difference | fail | 0.018326935172533 | 981 | Clue absent 490/987, present 505/981; direction +1. |
| Matched evaluation difference | fail | 0.016530159480208 | 1968 | Matched 1968/1968 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.017307567180688 | 981 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 542/1109, present 578/1114; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.017307567180688. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24137. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24136

First-person visual reports · an explicit seen report · both [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24134](#phase-24134) · [Earlier phase 21136](../../question_series/browse/vision_erasure.md#phase-21136) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00017862550270906 | 892 | Ordinary brier. N=1593, baseline 0.2495389347, candidate 0.2497175602. |
| Ordinary midpoint, log loss | fail | -0.00035918180260475 | 892 | Ordinary log. N=1593, baseline 0.6922238677, candidate 0.6925830496. |
| Sphere midpoint, Brier loss | fail | -0.00017881466233879 | 892 | Sphere brier. N=1593, baseline 0.2495389867, candidate 0.2497178014. |
| Sphere midpoint, log loss | fail | -0.00035956281563898 | 892 | Sphere log. N=1593, baseline 0.6922239719, candidate 0.6925835347. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1593, baseline 0.2495389347, candidate 0.2497175602. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1593, baseline 0.6922239719, candidate 0.6925835347. Score -0.00035956281563898. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24137

First-person visual reports · an explicit seen report · both [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24135](#phase-24135) · [Earlier phase 21137](../../question_series/browse/vision_overlap.md#phase-21137) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00011243853923382 | 1104 | Ordinary brier. N=1968, baseline 0.2498907478, candidate 0.2500031864. |
| Ordinary midpoint, log loss | fail | -0.00022490425499733 | 1104 | Ordinary log. N=1968, baseline 0.6929286518, candidate 0.6931535561. |
| Sphere midpoint, Brier loss | fail | -0.00011244293854157 | 1104 | Sphere brier. N=1968, baseline 0.2498907435, candidate 0.2500031865. |
| Sphere midpoint, log loss | fail | -0.00022491305816164 | 1104 | Sphere log. N=1968, baseline 0.6929286432, candidate 0.6931535562. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1968, baseline 0.2498907478, candidate 0.2500031864. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1968, baseline 0.6929286432, candidate 0.6931535562. Score -0.00022491305816164. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24138

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21138](../../question_series/browse/vision_enrichment.md#phase-21138) · [Earlier phase 21138](../../question_series/browse/vision_enrichment.md#phase-21138) (mixed) · Follow [24139](#phase-24139) / [24140](#phase-24140)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 5.2303679039467e-05 | 638 | Cross-fitted calibration. N=4037, baseline 0.2483581863, candidate 0.2483058826. |
| Evaluation Brier loss | pass | 9.2709279662928e-05 | 905 | Evaluation. N=3561, baseline 0.2495030555, candidate 0.2494103462. |
| Evaluation squared angular loss | pass | 0.0001960134840352 | 905 | Evaluation angular loss. N=3561, baseline 0.6148294089, candidate 0.6146333954. |
| Weakest evaluation block, Brier loss | fail | -0.00019839261034788 | 712 | Four block gains -0.0001315794, 0.0005242526, 0.0002167859, -0.0001983926. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation Brier loss, Evaluation squared angular loss. Failed — Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2483581863, candidate 0.2483058826. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a rightward spatial cue]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0001315794, 0.0005242526, 0.0002167859, -0.0001983926. Score -0.00019839261034788. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24139 and 24140. |

Ordinary decision code 39. Equivalent UAD sphere point (0.71910112359551, 0.53932584269663, -0.43820224719101).

## Phase 24139

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24138](#phase-24138) · [Earlier phase 21139](../../question_series/browse/vision_compression.md#phase-21139) (mixed) · Follow [24141](#phase-24141)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.027748299691848 | 905 | Clue absent 402/905, present 429/909; direction +1. |
| Evaluation rate difference | fail | 0.024372251383175 | 795 | Clue absent 366/798, present 384/795; direction +1. |
| Matched evaluation difference | fail | 0.026910117340517 | 1593 | Matched 1593/1593 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.023114389747955 | 795 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 402/905, present 429/909; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.023114389747955. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24141. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24140

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24138](#phase-24138) · [Earlier phase 21140](../../question_series/browse/vision_sphere.md#phase-21140) (mixed) · Follow [24142](#phase-24142)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0038229728045225 | 1109 | Clue absent 501/1109, present 499/1114; direction -1. |
| Evaluation rate difference | fail | 0.027612788885481 | 981 | Clue absent 479/987, present 449/981; direction -1. |
| Matched evaluation difference | fail | 0.028379692669961 | 1968 | Matched 1968/1968 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.026593420893636 | 981 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 501/1109, present 499/1114; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.026593420893636. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24142. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24141

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24139](#phase-24139) · [Earlier phase 21141](../../question_series/browse/vision_erasure.md#phase-21141) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00016809586140476 | 892 | Ordinary brier. N=1593, baseline 0.2491883502, candidate 0.2490202544. |
| Ordinary midpoint, log loss | pass | 0.00033865762726926 | 892 | Ordinary log. N=1593, baseline 0.6915234574, candidate 0.6911847998. |
| Sphere midpoint, Brier loss | pass | 0.00016812670455749 | 892 | Sphere brier. N=1593, baseline 0.249188446, candidate 0.2490203193. |
| Sphere midpoint, log loss | pass | 0.00033872016526337 | 892 | Sphere log. N=1593, baseline 0.6915236504, candidate 0.6911849302. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1593, baseline 0.2491883502, candidate 0.2490202544. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1593, baseline 0.6915236504, candidate 0.6911849302. Score 0.00033872016526337. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24142

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24140](#phase-24140) · [Earlier phase 21142](../../question_series/browse/vision_overlap.md#phase-21142) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -3.1593425706855e-05 | 1104 | Ordinary brier. N=1968, baseline 0.2496341384, candidate 0.2496657318. |
| Ordinary midpoint, log loss | fail | -6.3832300362554e-05 | 1104 | Ordinary log. N=1968, baseline 0.6924211435, candidate 0.6924849758. |
| Sphere midpoint, Brier loss | fail | -3.159438215572e-05 | 1104 | Sphere brier. N=1968, baseline 0.2496341424, candidate 0.2496657368. |
| Sphere midpoint, log loss | fail | -6.3834235203175e-05 | 1104 | Sphere log. N=1968, baseline 0.6924211516, candidate 0.6924849858. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [the second target orientation code] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1968, baseline 0.2496341384, candidate 0.2496657318. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a cue-side switch from the previous trial]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1968, baseline 0.6924211516, candidate 0.6924849858. Score -6.3834235203175e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24143

First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21143](../../question_series/browse/vision_enrichment.md#phase-21143) · [Earlier phase 21143](../../question_series/browse/vision_enrichment.md#phase-21143) (four_pass) · Follow [24144](#phase-24144) / [24145](#phase-24145)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00047397277646891 | 293 | Cross-fitted calibration. N=4037, baseline 0.2499709802, candidate 0.2494970074. |
| Evaluation Brier loss | fail | -0.00023302831056363 | 517 | Evaluation. N=3561, baseline 0.2494303891, candidate 0.2496634174. |
| Evaluation squared angular loss | pass | 4.3741952142073e-05 | 517 | Evaluation angular loss. N=3561, baseline 0.6156736344, candidate 0.6156298925. |
| Weakest evaluation block, Brier loss | fail | -0.0014319699849449 | 517 | Four block gains -0.00143197, -0.0008931377, -0.0005790361, 0.002761694. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2499709802, candidate 0.2494970074. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.00143197, -0.0008931377, -0.0005790361, 0.002761694. Score -0.0014319699849449. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24144 and 24145. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 24144

First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24143](#phase-24143) · [Earlier phase 21144](../../question_series/browse/vision_compression.md#phase-21144) (mixed) · Follow [24146](#phase-24146)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.081847939294748 | 517 | Clue absent 292/520, present 248/517; direction -1. |
| Evaluation rate difference | fail | 0.013030385364307 | 408 | Clue absent 237/433, present 218/408; direction -1. |
| Matched evaluation difference | fail | 0.013608269394714 | 841 | Matched 841/841 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.010579404972151 | 408 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 292/520, present 248/517; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.010579404972151. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24146. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24145

First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24143](#phase-24143) · [Earlier phase 21145](../../question_series/browse/vision_sphere.md#phase-21145) (four_pass) · Follow [24147](#phase-24147)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.040060515663139 | 1498 | Clue absent 747/1502, present 685/1498; direction -1. |
| Evaluation rate difference | fail | 0.021723144535474 | 1348 | Clue absent 663/1348, present 645/1372; direction -1. |
| Matched evaluation difference | fail | 0.020988496015117 | 2720 | Matched 2720/2720 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.020981304772863 | 1348 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 747/1502, present 685/1498; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.020981304772863. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24147. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24146

First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24144](#phase-24144) · [Earlier phase 21146](../../question_series/browse/vision_erasure.md#phase-21146) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 3.1465315092682e-05 | 98 | Ordinary brier. N=841, baseline 0.2488588964, candidate 0.2488274311. |
| Ordinary midpoint, log loss | pass | 6.0841107352716e-05 | 98 | Ordinary log. N=841, baseline 0.690861817, candidate 0.6908009759. |
| Sphere midpoint, Brier loss | pass | 3.1269257411787e-05 | 98 | Sphere brier. N=841, baseline 0.2488586692, candidate 0.2488273999. |
| Sphere midpoint, log loss | pass | 6.0446016899474e-05 | 98 | Sphere log. N=841, baseline 0.6908613594, candidate 0.6908009134. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=841, baseline 0.2488588964, candidate 0.2488274311. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=841, baseline 0.6908613594, candidate 0.6908009134. Score 6.0446016899474e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24147

First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24145](#phase-24145) · [Earlier phase 21147](../../question_series/browse/vision_overlap.md#phase-21147) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -7.8324328820184e-05 | 293 | Ordinary brier. N=2720, baseline 0.2495305236, candidate 0.2496088479. |
| Ordinary midpoint, log loss | fail | -0.00015684114884296 | 293 | Ordinary log. N=2720, baseline 0.6922077296, candidate 0.6923645708. |
| Sphere midpoint, Brier loss | fail | -7.8332803617215e-05 | 293 | Sphere brier. N=2720, baseline 0.2495305534, candidate 0.2496088863. |
| Sphere midpoint, log loss | fail | -0.00015685847716485 | 293 | Sphere log. N=2720, baseline 0.6922077896, candidate 0.692364648. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2720, baseline 0.2495305236, candidate 0.2496088479. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2720, baseline 0.6922077896, candidate 0.692364648. Score -0.00015685847716485. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24148

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21148](../../question_series/browse/vision_enrichment.md#phase-21148) · [Earlier phase 21148](../../question_series/browse/vision_enrichment.md#phase-21148) (four_pass) · Follow [24149](#phase-24149) / [24150](#phase-24150)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00015069594255468 | 286 | Cross-fitted calibration. N=4037, baseline 0.2479105765, candidate 0.2480612724. |
| Evaluation Brier loss | fail | -5.647688701807e-05 | 509 | Evaluation. N=3561, baseline 0.2495118043, candidate 0.2495682812. |
| Evaluation squared angular loss | fail | -6.5114743675543e-05 | 509 | Evaluation angular loss. N=3561, baseline 0.6147953181, candidate 0.6148604328. |
| Weakest evaluation block, Brier loss | fail | -0.00026864806930121 | 509 | Four block gains -0.0002686481, 8.742643e-05, -0.0001736568, 0.0002844441. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2479105765, candidate 0.2480612724. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a rightward spatial cue]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0002686481, 8.742643e-05, -0.0001736568, 0.0002844441. Score -0.00026864806930121. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24149 and 24150. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24149

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24148](#phase-24148) · [Earlier phase 21149](../../question_series/browse/vision_compression.md#phase-21149) (mixed) · Follow [24151](#phase-24151)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.003639042686194 | 509 | Clue absent 246/528, present 239/509; direction +1. |
| Evaluation rate difference | fail | -0.0087868384377443 | 403 | Clue absent 194/403, present 207/438; direction +1. |
| Matched evaluation difference | fail | -0.0054663264299433 | 841 | Matched 841/841 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.011268228015908 | 403 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 246/528, present 239/509; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.011268228015908. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24151. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24150

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24148](#phase-24148) · [Earlier phase 21150](../../question_series/browse/vision_sphere.md#phase-21150) (mixed) · Follow [24152](#phase-24152)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.012959351125698 | 1486 | Clue absent 657/1486, present 689/1514; direction +1. |
| Evaluation rate difference | fail | -0.0031939586267168 | 1338 | Clue absent 651/1382, present 626/1338; direction +1. |
| Matched evaluation difference | fail | -0.0035063830316387 | 2720 | Matched 2720/2720 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0039413427821727 | 1338 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 657/1486, present 689/1514; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0039413427821727. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24152. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24151

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24149](#phase-24149) · [Earlier phase 21151](../../question_series/browse/vision_erasure.md#phase-21151) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00013949607729763 | 509 | Ordinary brier. N=841, baseline 0.2495524771, candidate 0.2496919732. |
| Ordinary midpoint, log loss | fail | -0.00028037541583259 | 509 | Ordinary log. N=841, baseline 0.6922523859, candidate 0.6925327613. |
| Sphere midpoint, Brier loss | fail | -0.00013956110737809 | 509 | Sphere brier. N=841, baseline 0.2495524781, candidate 0.2496920392. |
| Sphere midpoint, log loss | fail | -0.00028050635249555 | 509 | Sphere log. N=841, baseline 0.6922523877, candidate 0.6925328941. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=841, baseline 0.2495524771, candidate 0.2496919732. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the second target orientation code]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=841, baseline 0.6922523877, candidate 0.6925328941. Score -0.00028050635249555. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24152

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24150](#phase-24150) · [Earlier phase 21152](../../question_series/browse/vision_overlap.md#phase-21152) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 4.2620708155833e-05 | 293 | Ordinary brier. N=2720, baseline 0.2495254576, candidate 0.2494828369. |
| Ordinary midpoint, log loss | pass | 8.621864183711e-05 | 293 | Ordinary log. N=2720, baseline 0.6922045916, candidate 0.6921183729. |
| Sphere midpoint, Brier loss | pass | 4.2629473342881e-05 | 293 | Sphere brier. N=2720, baseline 0.249525504, candidate 0.2494828745. |
| Sphere midpoint, log loss | pass | 8.6236123394312e-05 | 293 | Sphere log. N=2720, baseline 0.6922046853, candidate 0.6921184491. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2720, baseline 0.2495254576, candidate 0.2494828369. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a target present on the previous trial]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=2720, baseline 0.6922046853, candidate 0.6921184491. Score 8.6236123394312e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24153

First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21153](../../question_series/browse/vision_enrichment.md#phase-21153) · [Earlier phase 21153](../../question_series/browse/vision_enrichment.md#phase-21153) (four_pass) · Follow [24154](#phase-24154) / [24155](#phase-24155)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00032161379672602 | 522 | Cross-fitted calibration. N=4037, baseline 0.2507713648, candidate 0.250449751. |
| Evaluation Brier loss | fail | -4.6062574058175e-05 | 896 | Evaluation. N=3561, baseline 0.249589895, candidate 0.2496359576. |
| Evaluation squared angular loss | pass | 0.00032772524195457 | 896 | Evaluation angular loss. N=3561, baseline 0.6159657639, candidate 0.6156380387. |
| Weakest evaluation block, Brier loss | fail | -0.0012005597336567 | 712 | Four block gains -0.00120056, -0.0004568155, -0.0005864715, 0.002906342. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation, Evaluation squared angular loss. Failed — Evaluation Brier loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2507713648, candidate 0.250449751. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.00120056, -0.0004568155, -0.0005864715, 0.002906342. Score -0.0012005597336567. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24154 and 24155. |

Ordinary decision code 30. Equivalent UAD sphere point (0.58536585365854, 0.58536585365854, -0.5609756097561).

## Phase 24154

First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24153](#phase-24153) · [Earlier phase 21154](../../question_series/browse/vision_compression.md#phase-21154) (mixed) · Follow [24156](#phase-24156)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.06824733812667 | 896 | Clue absent 485/896, present 430/909; direction -1. |
| Evaluation rate difference | fail | 0.040078843626807 | 758 | Clue absent 411/761, present 379/758; direction -1. |
| Matched evaluation difference | fail | 0.038703642414088 | 1519 | Matched 1519/1519 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.038759582413087 | 758 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 485/896, present 430/909; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.038759582413087. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24156. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24155

First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24153](#phase-24153) · [Earlier phase 21155](../../question_series/browse/vision_sphere.md#phase-21155) (four_pass) · Follow [24157](#phase-24157)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.037215061396099 | 1106 | Clue absent 554/1126, present 503/1106; direction -1. |
| Evaluation rate difference | fail | 0.0058305513986416 | 1020 | Clue absent 489/1020, present 484/1022; direction -1. |
| Matched evaluation difference | fail | 0.0058075350742367 | 2042 | Matched 2042/2042 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0048501592417789 | 1020 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 554/1126, present 503/1106; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0048501592417789. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24157. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24156

First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24154](#phase-24154) · [Earlier phase 21156](../../question_series/browse/vision_erasure.md#phase-21156) (mixed)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -0.00033243324349169 | 889 | Ordinary brier. N=1519, baseline 0.249373321, candidate 0.2497057542. |
| Ordinary midpoint, log loss | fail | -0.00066558184757082 | 889 | Ordinary log. N=1519, baseline 0.6918930196, candidate 0.6925586014. |
| Sphere midpoint, Brier loss | fail | -0.00033259379993272 | 889 | Sphere brier. N=1519, baseline 0.2493731502, candidate 0.249705744. |
| Sphere midpoint, log loss | fail | -0.00066590396576993 | 889 | Sphere log. N=1519, baseline 0.691892677, candidate 0.692558581. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1519, baseline 0.249373321, candidate 0.2497057542. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1519, baseline 0.691892677, candidate 0.692558581. Score -0.00066590396576993. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24157

First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24155](#phase-24155) · [Earlier phase 21157](../../question_series/browse/vision_overlap.md#phase-21157) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -5.6469002850057e-05 | 1098 | Ordinary brier. N=2042, baseline 0.2494886683, candidate 0.2495451373. |
| Ordinary midpoint, log loss | fail | -0.00011318394601778 | 1098 | Ordinary log. N=2042, baseline 0.6921244665, candidate 0.6922376504. |
| Sphere midpoint, Brier loss | fail | -5.6440909181249e-05 | 1098 | Sphere brier. N=2042, baseline 0.2494887178, candidate 0.2495451587. |
| Sphere midpoint, log loss | fail | -0.00011312739859881 | 1098 | Sphere log. N=2042, baseline 0.692124566, candidate 0.6922376934. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2042, baseline 0.2494886683, candidate 0.2495451373. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2042, baseline 0.692124566, candidate 0.6922376934. Score -0.00011312739859881. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24158

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21158](../../question_series/browse/vision_enrichment.md#phase-21158) · [Earlier phase 21158](../../question_series/browse/vision_enrichment.md#phase-21158) (mixed) · Follow [24159](#phase-24159) / [24160](#phase-24160)

**Conclusion** · Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -0.00013705312766571 | 525 | Cross-fitted calibration. N=4037, baseline 0.248180868, candidate 0.2483179211. |
| Evaluation Brier loss | pass | 6.9547356862154e-05 | 866 | Evaluation. N=3561, baseline 0.2495674267, candidate 0.2494978794. |
| Evaluation squared angular loss | pass | 0.00013896585087692 | 866 | Evaluation angular loss. N=3561, baseline 0.6149190312, candidate 0.6147800654. |
| Weakest evaluation block, Brier loss | fail | -0.00022940057993431 | 712 | Four block gains -0.0002294006, 0.0002517755, 0.0003055837, -1.359888e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Evaluation Brier loss, Evaluation squared angular loss. Failed — Calibration Brier loss, grouped cross-validation, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.248180868, candidate 0.2483179211. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a cue-side switch from the previous trial]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0002294006, 0.0002517755, 0.0003055837, -1.359888e-05. Score -0.00022940057993431. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24159 and 24160. |

Ordinary decision code 12. Equivalent UAD sphere point (0.21621621621622, 0.64864864864865, -0.72972972972973).

## Phase 24159

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24158](#phase-24158) · [Earlier phase 21159](../../question_series/browse/vision_compression.md#phase-21159) (mixed) · Follow [24161](#phase-24161)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.01832695093547 | 866 | Clue absent 389/866, present 439/939; direction +1. |
| Evaluation rate difference | fail | 0.0084165744975192 | 758 | Clue absent 350/761, present 355/758; direction +1. |
| Matched evaluation difference | fail | 0.0078523598287794 | 1519 | Matched 1519/1519 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.0070973132837989 | 758 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 389/866, present 439/939; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.0070973132837989. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24161. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24160

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24158](#phase-24158) · [Earlier phase 21160](../../question_series/browse/vision_sphere.md#phase-21160) (mixed) · Follow [24162](#phase-24162)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0099203368109817 | 1087 | Clue absent 509/1145, present 494/1087; direction +1. |
| Evaluation rate difference | fail | 0.028866752818895 | 1011 | Clue absent 467/1011, present 506/1031; direction +1. |
| Matched evaluation difference | fail | 0.028106576964591 | 2042 | Matched 2042/2042 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.027877633135413 | 1011 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 509/1145, present 494/1087; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a cue-side switch from the previous trial], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.027877633135413. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24162. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24161

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24159](#phase-24159) · [Earlier phase 21161](../../question_series/browse/vision_erasure.md#phase-21161) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -8.3523720572493e-05 | 866 | Ordinary brier. N=1519, baseline 0.2487259902, candidate 0.2488095139. |
| Ordinary midpoint, log loss | fail | -0.00016812708320257 | 866 | Ordinary log. N=1519, baseline 0.6905971713, candidate 0.6907652984. |
| Sphere midpoint, Brier loss | fail | -8.3506766855229e-05 | 866 | Sphere brier. N=1519, baseline 0.24872601, candidate 0.2488095168. |
| Sphere midpoint, log loss | fail | -0.0001680929334239 | 866 | Sphere log. N=1519, baseline 0.6905972113, candidate 0.6907653042. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1519, baseline 0.2487259902, candidate 0.2488095139. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the second target orientation code]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=1519, baseline 0.6905972113, candidate 0.6907653042. Score -0.0001680929334239. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24162

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24160](#phase-24160) · [Earlier phase 21162](../../question_series/browse/vision_overlap.md#phase-21162) (four_fail)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | fail | -4.5106273774742e-05 | 1087 | Ordinary brier. N=2042, baseline 0.2501109607, candidate 0.2501560669. |
| Ordinary midpoint, log loss | fail | -9.1137117838147e-05 | 1087 | Ordinary log. N=2042, baseline 0.6933778414, candidate 0.6934689785. |
| Sphere midpoint, Brier loss | fail | -4.5104690911901e-05 | 1087 | Sphere brier. N=2042, baseline 0.2501109946, candidate 0.2501560993. |
| Sphere midpoint, log loss | fail | -9.1133948193822e-05 | 1087 | Sphere log. N=2042, baseline 0.69337791, candidate 0.6934690439. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [signed target contrast above the calibration median] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=2042, baseline 0.2501109607, candidate 0.2501560669. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [a cue-side switch from the previous trial]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Fail. Sphere log. N=2042, baseline 0.69337791, candidate 0.6934690439. Score -9.1133948193822e-05. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. This is a terminal measurement question in the registered tree. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24163

First-person visual reports · an explicit seen report · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21163](../../question_series/browse/vision_enrichment.md#phase-21163) · [Earlier phase 21163](../../question_series/browse/vision_enrichment.md#phase-21163) (four_pass) · Follow [24164](#phase-24164) / [24165](#phase-24165)

**Conclusion** · Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | pass | 0.00066913654119161 | 641 | Cross-fitted calibration. N=4037, baseline 0.2501111006, candidate 0.249441964. |
| Evaluation Brier loss | fail | -0.00043858123785304 | 919 | Evaluation. N=3561, baseline 0.2499484017, candidate 0.2503869829. |
| Evaluation squared angular loss | fail | -0.00015629529200167 | 919 | Evaluation angular loss. N=3561, baseline 0.6166128861, candidate 0.6167691814. |
| Weakest evaluation block, Brier loss | fail | -0.0020683577175875 | 712 | Four block gains -0.001109744, -0.002068358, -0.0008677385, 0.002889166. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | Supported — Calibration Brier loss, grouped cross-validation. Failed — Evaluation Brier loss, Evaluation squared angular loss, Weakest evaluation block, Brier loss. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2501111006, candidate 0.249441964. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [the second target orientation code]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.001109744, -0.002068358, -0.0008677385, 0.002889166. Score -0.0020683577175875. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24164 and 24165. |

Ordinary decision code 27. Equivalent UAD sphere point (0.65753424657534, 0, -0.75342465753425).

## Phase 24164

First-person visual reports · an explicit seen report · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24163](#phase-24163) · [Earlier phase 21164](../../question_series/browse/vision_compression.md#phase-21164) (mixed) · Follow [24166](#phase-24166)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.015756776086428 | 919 | Clue absent 468/919, present 455/922; direction -1. |
| Evaluation rate difference | fail | 0.022170560921709 | 782 | Clue absent 425/824, present 386/782; direction -1. |
| Matched evaluation difference | fail | 0.022408110989321 | 1606 | Matched 1606/1606 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.020891788543193 | 782 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 468/919, present 455/922; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.020891788543193. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24166. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24165

First-person visual reports · an explicit seen report · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24163](#phase-24163) · [Earlier phase 21165](../../question_series/browse/vision_sphere.md#phase-21165) (mixed) · Follow [24167](#phase-24167)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.080350603320064 | 1093 | Clue absent 571/1103, present 478/1093; direction -1. |
| Evaluation rate difference | fail | 0.018386825898401 | 957 | Clue absent 475/957, present 477/998; direction -1. |
| Matched evaluation difference | fail | 0.018560837280275 | 1955 | Matched 1955/1955 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.017341893818986 | 957 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 571/1103, present 478/1093; direction -1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [the second target orientation code], calibration direction -1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.017341893818986. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24167. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24166

First-person visual reports · an explicit seen report · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24164](#phase-24164) · [Earlier phase 21166](../../question_series/browse/vision_erasure.md#phase-21166) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.00046298010232329 | 902 | Ordinary brier. N=1606, baseline 0.2499158361, candidate 0.249452856. |
| Ordinary midpoint, log loss | pass | 0.00092612342084752 | 902 | Ordinary log. N=1606, baseline 0.6929788477, candidate 0.6920527243. |
| Sphere midpoint, Brier loss | pass | 0.00046307965444417 | 902 | Sphere brier. N=1606, baseline 0.249915834, candidate 0.2494527544. |
| Sphere midpoint, log loss | pass | 0.00092632262975656 | 902 | Sphere log. N=1606, baseline 0.6929788436, candidate 0.692052521. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1606, baseline 0.2499158361, candidate 0.249452856. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [signed target contrast above the calibration median]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1606, baseline 0.6929788436, candidate 0.692052521. Score 0.00092632262975656. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24167

First-person visual reports · an explicit seen report · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24165](#phase-24165) · [Earlier phase 21167](../../question_series/browse/vision_overlap.md#phase-21167) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 5.1561118130011e-05 | 1088 | Ordinary brier. N=1955, baseline 0.2499590096, candidate 0.2499074485. |
| Ordinary midpoint, log loss | pass | 0.00010497816690525 | 1088 | Ordinary log. N=1955, baseline 0.693067254, candidate 0.6929622759. |
| Sphere midpoint, Brier loss | pass | 5.2281359425671e-05 | 1088 | Sphere brier. N=1955, baseline 0.2499597329, candidate 0.2499074516. |
| Sphere midpoint, log loss | pass | 0.00010642918868353 | 1088 | Sphere log. N=1955, baseline 0.6930687112, candidate 0.6929622821. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · an explicit seen report · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1955, baseline 0.2499590096, candidate 0.2499074485. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [a rightward spatial cue]. Third clue [the second target orientation code]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1955, baseline 0.6930687112, candidate 0.6929622821. Score 0.00010642918868353. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24168

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks?

[Parent 21168](../../question_series/browse/vision_enrichment.md#phase-21168) · [Earlier phase 21168](../../question_series/browse/vision_enrichment.md#phase-21168) (four_pass) · Follow [24169](#phase-24169) / [24170](#phase-24170)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration Brier loss, grouped cross-validation | fail | -8.8588680559776e-05 | 643 | Cross-fitted calibration. N=4037, baseline 0.2479214552, candidate 0.2480100439. |
| Evaluation Brier loss | fail | -0.00018287275567411 | 915 | Evaluation. N=3561, baseline 0.249402262, candidate 0.2495851347. |
| Evaluation squared angular loss | fail | -0.00026263374136837 | 915 | Evaluation angular loss. N=3561, baseline 0.6146357481, candidate 0.6148983819. |
| Weakest evaluation block, Brier loss | fail | -0.00035653949461575 | 712 | Four block gains -0.0001865963, -4.93557e-05, -0.0003565395, -6.26641e-05. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Does adding a third measurement selected in calibration improve predictions beyond the two-clue rule across calibration, evaluation and evaluation blocks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use the full panel. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration Brier loss, grouped cross-validation. Cross-fitted calibration. N=4037, baseline 0.2479214552, candidate 0.2480100439. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue. Use third clue [a rightward spatial cue]. |
| **If** | If the result must survive the weakest evaluation block, does it? | Fail. Four block gains -0.0001865963, -4.93557e-05, -0.0003565395, -6.26641e-05. Score -0.00035653949461575. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24169 and 24170. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24169

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24168](#phase-24168) · [Earlier phase 21169](../../question_series/browse/vision_compression.md#phase-21169) (mixed) · Follow [24171](#phase-24171)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.020740242419951 | 915 | Clue absent 419/926, present 433/915; direction +1. |
| Evaluation rate difference | fail | -0.031040392056513 | 801 | Clue absent 398/801, present 375/805; direction +1. |
| Matched evaluation difference | fail | -0.029373871487685 | 1606 | Matched 1606/1606 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | -0.0322888315072 | 801 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 419/926, present 433/915; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score -0.0322888315072. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24171. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24170

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks?

[Parent 24168](#phase-24168) · [Earlier phase 21170](../../question_series/browse/vision_sphere.md#phase-21170) (mixed) · Follow [24172](#phase-24172)

**Conclusion** · All four checks failed the registered criterion in this setting. Compound answer **no**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Calibration rate difference | fail | 0.0018979613506052 | 1088 | Clue absent 484/1088, present 495/1108; direction +1. |
| Evaluation rate difference | fail | 0.017410389088443 | 971 | Clue absent 447/984, present 458/971; direction +1. |
| Matched evaluation difference | fail | 0.017066408792509 | 1955 | Matched 1955/1955 evaluation cases on the two remaining clues. |
| Worst single label flip | fail | 0.016380522971038 | 971 | Smallest directional difference after one feasible evaluation label flip. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does the calibration-selected third clue separate the outcome by at least ten percentage points in its calibration direction under all four checks? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks failed the registered criterion in this setting. Calibration rate difference. Clue absent 484/1088, present 495/1108; direction +1. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label. Third clue [a rightward spatial cue], calibration direction +1. Next branch: replace. |
| **If** | If a single evaluation label can be changed, does the separation survive? | Fail. Smallest directional difference after one feasible evaluation label flip. Score 0.016380522971038. |
| **Can** | Can the complete claim be supported here, and which question follows? | No. Follow 24172. |

Ordinary decision code 0. Equivalent UAD sphere point (0, 0, -1).

## Phase 24171

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24169](#phase-24169) · [Earlier phase 21171](../../question_series/browse/vision_erasure.md#phase-21171) (mixed)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 0.0001143439847765 | 902 | Ordinary brier. N=1606, baseline 0.250179211, candidate 0.2500648671. |
| Ordinary midpoint, log loss | pass | 0.0002301999953831 | 902 | Ordinary log. N=1606, baseline 0.6935105131, candidate 0.6932803131. |
| Sphere midpoint, Brier loss | pass | 0.00011441059657463 | 902 | Sphere brier. N=1606, baseline 0.2501792952, candidate 0.2500648846. |
| Sphere midpoint, log loss | pass | 0.0002303342394574 | 902 | Sphere log. N=1606, baseline 0.6935106827, candidate 0.6932803485. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is present, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule holds. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1606, baseline 0.250179211, candidate 0.2500648671. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [signed target contrast above the calibration median]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1606, baseline 0.6935106827, candidate 0.6932803485. Score 0.0002303342394574. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).

## Phase 24172

First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries?

[Parent 24170](#phase-24170) · [Earlier phase 21172](../../question_series/browse/vision_overlap.md#phase-21172) (four_fail)

**Conclusion** · All four checks supported the stated claim in this setting. Compound answer **yes**.

| Check | Decision | Score | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Ordinary midpoint, Brier loss | pass | 5.1700980724267e-05 | 1088 | Ordinary brier. N=1955, baseline 0.2489082957, candidate 0.2488565947. |
| Ordinary midpoint, log loss | pass | 0.00010442032043445 | 1088 | Ordinary log. N=1955, baseline 0.690966629, candidate 0.6908622087. |
| Sphere midpoint, Brier loss | pass | 5.1649916309515e-05 | 1088 | Sphere brier. N=1955, baseline 0.2489082966, candidate 0.2488566466. |
| Sphere midpoint, log loss | pass | 0.00010431702225988 | 1088 | Sphere log. N=1955, baseline 0.6909666307, candidate 0.6908623137. |

| Perspective | Question | Answer |
| --- | --- | --- |
| **Who** | Who or what supplied the observations for this question? | Human observers giving consecutive seen/unseen reports in the informative-cue task. |
| **What** | What specific proposition does this phase test? | First-person visual reports · a changed seen/unseen report relative to the preceding trial · both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Where the rule is absent, does a fourth clue improve predictions in the registered add-or-replace branch under both scoring losses and both geometries? |
| **Where** | Where is the comparison made and which cases enter? | The informative-cue target-present trials. Source `results/focal_view/public_inputs.tsv`. Use cases where the rule is absent. |
| **Why** | Why did the four checks lead to this conclusion? | All four checks supported the stated claim in this setting. Ordinary midpoint, Brier loss. Ordinary brier. N=1955, baseline 0.2489082957, candidate 0.2488565947. |
| **When** | When were the measurements or evaluation partitions defined? | Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. |
| **How** | How was this proposition tested? | Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss. Replace using fourth clue [the second target orientation code]. Third clue [a rightward spatial cue]. |
| **If** | If the candidate uses spherical pooling and log loss, is the improvement retained? | Pass. Sphere log. N=1955, baseline 0.6909666307, candidate 0.6908623137. Score 0.00010431702225988. |
| **Can** | Can the complete claim be supported here, and which question follows? | Yes. This is a terminal measurement question in the registered tree. |

Ordinary decision code 40. Equivalent UAD sphere point (0.66666666666667, 0.66666666666667, -0.33333333333333).
